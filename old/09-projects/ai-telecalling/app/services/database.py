"""Database layer — MySQL via aiomysql (async connection pool).

Tables:
- companies:         business info for agent builder
- products:          product/service info per company
- target_customers:  who we're calling
- agent_configs:     dynamic agent configurations
- knowledge_entries: FAQ, objection handling, scripts
- leads:             people we call
- calls:             individual call records
- call_results:      structured call outcomes
- call_transcripts:  full transcripts
- campaigns:         batch calling campaigns
- call_block_rules:  DND, time windows, frequency caps
- openai_usage:      token + cost tracking
"""

import aiomysql
import json
import logging
from app.config import settings
from app.services.currency import usd_to_inr

logger = logging.getLogger(__name__)

_pool: aiomysql.Pool | None = None

SCHEMA = """
CREATE TABLE IF NOT EXISTS companies (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    website VARCHAR(300),
    location VARCHAR(200),
    contact_info TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    company_id INT NOT NULL,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    features TEXT,
    benefits TEXT,
    pricing TEXT,
    demo_info TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (company_id) REFERENCES companies(id)
);

CREATE TABLE IF NOT EXISTS target_customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    company_id INT NOT NULL,
    industry VARCHAR(200),
    business_size VARCHAR(100),
    location VARCHAR(200),
    profile_description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (company_id) REFERENCES companies(id)
);

CREATE TABLE IF NOT EXISTS agent_configs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    company_id INT,
    product_id INT,
    target_customer_id INT,
    name VARCHAR(200) NOT NULL,
    language VARCHAR(10) DEFAULT 'en',
    tone VARCHAR(100) DEFAULT 'professional',
    opening_script TEXT,
    questions TEXT,
    objection_handling TEXT,
    closing_script TEXT,
    rules TEXT,
    conversation_flow TEXT,
    bland_voice VARCHAR(100) DEFAULT 'maya',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (company_id) REFERENCES companies(id),
    FOREIGN KEY (product_id) REFERENCES products(id),
    FOREIGN KEY (target_customer_id) REFERENCES target_customers(id)
);

CREATE TABLE IF NOT EXISTS knowledge_entries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    agent_config_id INT NOT NULL,
    category VARCHAR(50) NOT NULL DEFAULT 'faq',
    question TEXT NOT NULL,
    answer TEXT NOT NULL,
    priority INT DEFAULT 0,
    FOREIGN KEY (agent_config_id) REFERENCES agent_configs(id)
);

CREATE TABLE IF NOT EXISTS leads (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    phone_number VARCHAR(30) UNIQUE NOT NULL,
    email VARCHAR(200),
    company_name VARCHAR(200),
    source VARCHAR(100),
    status VARCHAR(30) DEFAULT 'new',
    language VARCHAR(10) DEFAULT 'en',
    lead_score INT DEFAULT 0,
    last_call_id INT,
    dnd BOOLEAN DEFAULT FALSE,
    dnd_reason VARCHAR(200),
    follow_up_date VARCHAR(30),
    notes TEXT,
    call_count INT DEFAULT 0,
    last_called_at TIMESTAMP NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS campaigns (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    agent_config_id INT,
    description TEXT,
    phone_list JSON,
    status VARCHAR(20) DEFAULT 'draft',
    total_count INT DEFAULT 0,
    completed_count INT DEFAULT 0,
    failed_count INT DEFAULT 0,
    interested_count INT DEFAULT 0,
    schedule_start VARCHAR(30),
    schedule_end VARCHAR(30),
    calling_days JSON,
    calling_hours_start VARCHAR(10) DEFAULT '10:00',
    calling_hours_end VARCHAR(10) DEFAULT '18:00',
    max_calls_per_day INT DEFAULT 1000,
    max_attempts_per_lead INT DEFAULT 3,
    retry_delay_hours INT DEFAULT 24,
    delay_between_calls INT DEFAULT 5,
    language VARCHAR(10) DEFAULT 'en',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (agent_config_id) REFERENCES agent_configs(id)
);

CREATE TABLE IF NOT EXISTS calls (
    id INT AUTO_INCREMENT PRIMARY KEY,
    call_id VARCHAR(100) UNIQUE,
    lead_id INT,
    agent_config_id INT,
    campaign_id INT,
    direction VARCHAR(20) NOT NULL,
    status VARCHAR(30) DEFAULT 'queued',
    duration_seconds INT DEFAULT 0,
    bland_cost REAL DEFAULT 0.0,
    openai_cost REAL DEFAULT 0.0,
    recording_url TEXT,
    recording_local_path TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (lead_id) REFERENCES leads(id),
    FOREIGN KEY (agent_config_id) REFERENCES agent_configs(id),
    FOREIGN KEY (campaign_id) REFERENCES campaigns(id)
);

CREATE TABLE IF NOT EXISTS call_results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    call_id VARCHAR(100) UNIQUE,
    lead_status VARCHAR(30),
    interest_level VARCHAR(20),
    sentiment VARCHAR(20),
    pain_points JSON,
    current_solution VARCHAR(200),
    budget VARCHAR(100),
    decision_maker BOOLEAN DEFAULT FALSE,
    demo_requested BOOLEAN DEFAULT FALSE,
    callback_required BOOLEAN DEFAULT FALSE,
    lead_score INT DEFAULT 0,
    summary TEXT,
    key_points JSON,
    FOREIGN KEY (call_id) REFERENCES calls(call_id)
);

CREATE TABLE IF NOT EXISTS call_transcripts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    call_id VARCHAR(100) UNIQUE,
    full_transcript TEXT,
    conversation_flow_log JSON,
    FOREIGN KEY (call_id) REFERENCES calls(call_id)
);

CREATE TABLE IF NOT EXISTS call_block_rules (
    id INT AUTO_INCREMENT PRIMARY KEY,
    campaign_id INT,
    rule_type VARCHAR(50) NOT NULL,
    config_json TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (campaign_id) REFERENCES campaigns(id)
);

CREATE TABLE IF NOT EXISTS openai_usage (
    id INT AUTO_INCREMENT PRIMARY KEY,
    model VARCHAR(50),
    prompt_tokens INT DEFAULT 0,
    completion_tokens INT DEFAULT 0,
    total_cost REAL DEFAULT 0.0,
    call_id VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""


async def get_pool() -> aiomysql.Pool:
    global _pool
    if _pool is None or _pool.closed:
        _pool = await aiomysql.create_pool(
            host=settings.MYSQL_HOST,
            port=settings.MYSQL_PORT,
            user=settings.MYSQL_USER,
            password=settings.MYSQL_PASSWORD,
            db=settings.MYSQL_DB,
            autocommit=True,
            minsize=2,
            maxsize=10,
            charset="utf8mb4",
        )
        logger.info(f"MySQL pool: {settings.MYSQL_HOST}:{settings.MYSQL_PORT}/{settings.MYSQL_DB}")
    return _pool


async def close_pool():
    global _pool
    if _pool and not _pool.closed:
        _pool.close()
        await _pool.wait_closed()
        _pool = None
        logger.info("MySQL pool closed.")


async def init_db():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            for stmt in SCHEMA.split(";"):
                stmt = stmt.strip()
                if stmt:
                    try:
                        await cur.execute(stmt)
                    except Exception as e:
                        logger.warning(f"Schema stmt warning: {e}")
    logger.info("All tables created/verified.")


# ── Companies ─────────────────────────────────────────────────

async def insert_company(name, description=None, website=None, location=None, contact_info=None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO companies (name, description, website, location, contact_info) "
                "VALUES (%s, %s, %s, %s, %s)",
                (name, description, website, location, contact_info),
            )
            return cur.lastrowid


async def get_companies():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("SELECT * FROM companies ORDER BY created_at DESC")
            return [dict(r) for r in await cur.fetchall()]


async def get_company(company_id: int):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("SELECT * FROM companies WHERE id = %s", (company_id,))
            row = await cur.fetchone()
            return dict(row) if row else None


# ── Products ──────────────────────────────────────────────────

async def insert_product(company_id, name, description=None, features=None,
                          benefits=None, pricing=None, demo_info=None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO products (company_id, name, description, features, benefits, pricing, demo_info) "
                "VALUES (%s, %s, %s, %s, %s, %s, %s)",
                (company_id, name, description, features, benefits, pricing, demo_info),
            )
            return cur.lastrowid


async def get_products(company_id: int = None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            if company_id:
                await cur.execute("SELECT * FROM products WHERE company_id = %s", (company_id,))
            else:
                await cur.execute("SELECT * FROM products ORDER BY created_at DESC")
            return [dict(r) for r in await cur.fetchall()]


async def get_product(product_id: int):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("SELECT * FROM products WHERE id = %s", (product_id,))
            row = await cur.fetchone()
            return dict(row) if row else None


# ── Target Customers ──────────────────────────────────────────

async def insert_target_customer(company_id, industry=None, business_size=None,
                                  location=None, profile_description=None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO target_customers (company_id, industry, business_size, location, profile_description) "
                "VALUES (%s, %s, %s, %s, %s)",
                (company_id, industry, business_size, location, profile_description),
            )
            return cur.lastrowid


async def get_target_customers(company_id: int = None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            if company_id:
                await cur.execute("SELECT * FROM target_customers WHERE company_id = %s", (company_id,))
            else:
                await cur.execute("SELECT * FROM target_customers")
            return [dict(r) for r in await cur.fetchall()]


# ── Agent Configs ─────────────────────────────────────────────

async def insert_agent_config(company_id, name, product_id=None, target_customer_id=None,
                               language="en", tone="professional", opening_script=None,
                               questions=None, objection_handling=None, closing_script=None,
                               rules=None, conversation_flow=None, bland_voice="maya"):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO agent_configs "
                "(company_id, product_id, target_customer_id, name, language, tone, "
                "opening_script, questions, objection_handling, closing_script, "
                "rules, conversation_flow, bland_voice) "
                "VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                (company_id, product_id, target_customer_id, name, language, tone,
                 opening_script, questions, objection_handling, closing_script,
                 rules, conversation_flow, bland_voice),
            )
            return cur.lastrowid


async def get_agent_configs(company_id: int = None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            if company_id:
                await cur.execute(
                    "SELECT * FROM agent_configs WHERE company_id = %s AND is_active = TRUE",
                    (company_id,),
                )
            else:
                await cur.execute("SELECT * FROM agent_configs WHERE is_active = TRUE")
            return [dict(r) for r in await cur.fetchall()]


async def get_agent_config(config_id: int):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("SELECT * FROM agent_configs WHERE id = %s", (config_id,))
            row = await cur.fetchone()
            return dict(row) if row else None


async def update_agent_config(config_id: int, **kwargs):
    if not kwargs:
        return
    set_clause = ", ".join(f"{k} = %s" for k in kwargs)
    values = list(kwargs.values()) + [config_id]
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(f"UPDATE agent_configs SET {set_clause} WHERE id = %s", values)


# ── Knowledge Entries ─────────────────────────────────────────

async def insert_knowledge(agent_config_id, category, question, answer, priority=0):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO knowledge_entries (agent_config_id, category, question, answer, priority) "
                "VALUES (%s, %s, %s, %s, %s)",
                (agent_config_id, category, question, answer, priority),
            )
            return cur.lastrowid


async def get_knowledge(agent_config_id: int, category: str = None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            if category:
                await cur.execute(
                    "SELECT * FROM knowledge_entries WHERE agent_config_id = %s AND category = %s ORDER BY priority DESC",
                    (agent_config_id, category),
                )
            else:
                await cur.execute(
                    "SELECT * FROM knowledge_entries WHERE agent_config_id = %s ORDER BY priority DESC",
                    (agent_config_id,),
                )
            return [dict(r) for r in await cur.fetchall()]


async def delete_knowledge(entry_id: int):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("DELETE FROM knowledge_entries WHERE id = %s", (entry_id,))


# ── Leads ─────────────────────────────────────────────────────

async def insert_lead(name, phone_number, email=None, company_name=None,
                       source=None, language="en", notes=None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT IGNORE INTO leads (name, phone_number, email, company_name, source, language, notes) "
                "VALUES (%s, %s, %s, %s, %s, %s, %s)",
                (name, phone_number, email, company_name, source, language, notes),
            )
            return cur.lastrowid


async def get_lead(phone_number: str):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("SELECT * FROM leads WHERE phone_number = %s", (phone_number,))
            row = await cur.fetchone()
            return dict(row) if row else None


async def get_lead_by_id(lead_id: int):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("SELECT * FROM leads WHERE id = %s", (lead_id,))
            row = await cur.fetchone()
            return dict(row) if row else None


async def update_lead(phone_number: str, **kwargs):
    if not kwargs:
        return
    set_parts, values = [], []
    for k, v in kwargs.items():
        if v == "CURRENT_TIMESTAMP":
            set_parts.append(f"{k} = CURRENT_TIMESTAMP")
        else:
            set_parts.append(f"{k} = %s")
            values.append(v)
    values.append(phone_number)
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(f"UPDATE leads SET {', '.join(set_parts)} WHERE phone_number = %s", values)


async def get_leads(status=None, dnd=False, limit=100, offset=0):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            where = ["dnd = %s"]
            params = [dnd]
            if status:
                where.append("status = %s")
                params.append(status)
            where_clause = " AND ".join(where)
            params.extend([limit, offset])
            await cur.execute(
                f"SELECT * FROM leads WHERE {where_clause} ORDER BY updated_at DESC LIMIT %s OFFSET %s",
                params,
            )
            return [dict(r) for r in await cur.fetchall()]


async def import_leads_bulk(leads_data: list[dict]):
    pool = await get_pool()
    inserted = 0
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            for lead in leads_data:
                try:
                    await cur.execute(
                        "INSERT IGNORE INTO leads (name, phone_number, email, company_name, source, language) "
                        "VALUES (%s, %s, %s, %s, %s, %s)",
                        (
                            lead.get("name", ""),
                            lead.get("phone", ""),
                            lead.get("email", ""),
                            lead.get("company", ""),
                            lead.get("source", "csv"),
                            lead.get("language", "en"),
                        ),
                    )
                    if cur.rowcount > 0:
                        inserted += 1
                except Exception:
                    pass
    return inserted


# ── Calls ─────────────────────────────────────────────────────

async def insert_call(call_id, lead_id, agent_config_id, direction,
                       campaign_id=None, status="queued"):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO calls (call_id, lead_id, agent_config_id, campaign_id, direction, status) "
                "VALUES (%s, %s, %s, %s, %s, %s)",
                (call_id, lead_id, agent_config_id, campaign_id, direction, status),
            )
            return cur.lastrowid


async def update_call(call_id: str, **kwargs):
    if not kwargs:
        return
    set_clause = ", ".join(f"{k} = %s" for k in kwargs)
    values = list(kwargs.values()) + [call_id]
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(f"UPDATE calls SET {set_clause} WHERE call_id = %s", values)


async def get_call(call_id: str):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("SELECT * FROM calls WHERE call_id = %s", (call_id,))
            row = await cur.fetchone()
            return dict(row) if row else None


async def get_calls(limit=50, offset=0):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute(
                "SELECT c.*, l.name as lead_name, l.phone_number, ac.name as agent_name "
                "FROM calls c "
                "LEFT JOIN leads l ON c.lead_id = l.id "
                "LEFT JOIN agent_configs ac ON c.agent_config_id = ac.id "
                "ORDER BY c.created_at DESC LIMIT %s OFFSET %s",
                (limit, offset),
            )
            rows = [dict(r) for r in await cur.fetchall()]
            for row in rows:
                if "bland_cost" in row and row["bland_cost"]:
                    row["bland_cost"] = usd_to_inr(row["bland_cost"])
            return rows


# ── Call Results ──────────────────────────────────────────────

async def insert_call_result(call_id, lead_status, interest_level, sentiment,
                              pain_points=None, current_solution=None, budget=None,
                              decision_maker=False, demo_requested=False,
                              callback_required=False, lead_score=0,
                              summary=None, key_points=None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO call_results "
                "(call_id, lead_status, interest_level, sentiment, pain_points, "
                "current_solution, budget, decision_maker, demo_requested, "
                "callback_required, lead_score, summary, key_points) "
                "VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                (call_id, lead_status, interest_level, sentiment,
                 json.dumps(pain_points or []), current_solution, budget,
                 decision_maker, demo_requested, callback_required,
                 lead_score, summary, json.dumps(key_points or [])),
            )


async def get_call_result(call_id: str):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("SELECT * FROM call_results WHERE call_id = %s", (call_id,))
            row = await cur.fetchone()
            if row:
                d = dict(row)
                for k in ("pain_points", "key_points"):
                    if isinstance(d.get(k), str):
                        d[k] = json.loads(d[k])
                return d
            return None


# ── Call Transcripts ──────────────────────────────────────────

async def insert_transcript(call_id, full_transcript, flow_log=None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO call_transcripts (call_id, full_transcript, conversation_flow_log) "
                "VALUES (%s, %s, %s)",
                (call_id, full_transcript, json.dumps(flow_log or [])),
            )


# ── Campaigns ─────────────────────────────────────────────────

async def insert_campaign(name, agent_config_id, phone_list, description=None,
                           schedule_start=None, schedule_end=None, calling_days=None,
                           calling_hours_start="10:00", calling_hours_end="18:00",
                           max_calls_per_day=1000, max_attempts_per_lead=3,
                           retry_delay_hours=24, delay_between_calls=5, language="en"):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO campaigns "
                "(name, agent_config_id, description, phone_list, total_count, "
                "schedule_start, schedule_end, calling_days, calling_hours_start, calling_hours_end, "
                "max_calls_per_day, max_attempts_per_lead, retry_delay_hours, delay_between_calls, language) "
                "VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                (name, agent_config_id, description, json.dumps(phone_list),
                 len(phone_list), schedule_start, schedule_end,
                 json.dumps(calling_days or ["mon","tue","wed","thu","fri","sat"]),
                 calling_hours_start, calling_hours_end,
                 max_calls_per_day, max_attempts_per_lead, retry_delay_hours,
                 delay_between_calls, language),
            )
            return cur.lastrowid


async def get_campaign(campaign_id: int):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("SELECT * FROM campaigns WHERE id = %s", (campaign_id,))
            row = await cur.fetchone()
            if row:
                d = dict(row)
                for k in ("phone_list", "calling_days"):
                    if isinstance(d.get(k), str):
                        d[k] = json.loads(d[k])
                return d
            return None


async def get_campaigns(limit=50):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("SELECT * FROM campaigns ORDER BY created_at DESC LIMIT %s", (limit,))
            rows = await cur.fetchall()
            result = []
            for r in rows:
                d = dict(r)
                for k in ("phone_list", "calling_days"):
                    if isinstance(d.get(k), str):
                        d[k] = json.loads(d[k])
                result.append(d)
            return result


async def update_campaign(campaign_id: int, **kwargs):
    if not kwargs:
        return
    set_clause = ", ".join(f"{k} = %s" for k in kwargs)
    values = list(kwargs.values()) + [campaign_id]
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(f"UPDATE campaigns SET {set_clause} WHERE id = %s", values)


# ── Call Block Rules ──────────────────────────────────────────

async def get_call_block_rules(campaign_id: int = None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            if campaign_id:
                await cur.execute(
                    "SELECT * FROM call_block_rules WHERE (campaign_id = %s OR campaign_id IS NULL) AND is_active = TRUE",
                    (campaign_id,),
                )
            else:
                await cur.execute("SELECT * FROM call_block_rules WHERE campaign_id IS NULL AND is_active = TRUE")
            return [dict(r) for r in await cur.fetchall()]


async def insert_call_block_rule(campaign_id, rule_type, config_json):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO call_block_rules (campaign_id, rule_type, config_json) VALUES (%s, %s, %s)",
                (campaign_id, rule_type, json.dumps(config_json)),
            )
            return cur.lastrowid


# ── OpenAI Usage ──────────────────────────────────────────────

async def insert_openai_usage(model, prompt_tokens, completion_tokens, total_cost, call_id=None):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute(
                "INSERT INTO openai_usage (model, prompt_tokens, completion_tokens, total_cost, call_id) "
                "VALUES (%s, %s, %s, %s, %s)",
                (model, prompt_tokens, completion_tokens, total_cost, call_id),
            )


# ── Cost Queries ──────────────────────────────────────────────

async def get_today_cost():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute(
                "SELECT COALESCE(SUM(bland_cost + openai_cost), 0) as total "
                "FROM calls WHERE DATE(created_at) = CURDATE()"
            )
            row = await cur.fetchone()
            return float(row["total"]) if row else 0.0


async def get_monthly_cost():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute(
                "SELECT COALESCE(SUM(bland_cost + openai_cost), 0) as total "
                "FROM calls WHERE YEAR(created_at) = YEAR(CURDATE()) "
                "AND MONTH(created_at) = MONTH(CURDATE())"
            )
            row = await cur.fetchone()
            return float(row["total"]) if row else 0.0


async def get_cost_analytics():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            stats = {}

            await cur.execute("SELECT COALESCE(SUM(bland_cost), 0) as t FROM calls")
            bland_total = float((await cur.fetchone())["t"])

            await cur.execute("SELECT COALESCE(SUM(total_cost), 0) as t FROM openai_usage")
            openai_total = float((await cur.fetchone())["t"])

            stats["bland_total"] = round(bland_total, 4)
            stats["openai_total"] = round(openai_total, 4)
            stats["combined_total"] = round(bland_total + openai_total, 4)
            stats["today_cost"] = await get_today_cost()
            stats["monthly_cost"] = await get_monthly_cost()

            # Also expose INR versions for display
            stats["bland_total_inr"] = usd_to_inr(bland_total)
            stats["openai_total_inr"] = usd_to_inr(openai_total)
            stats["combined_total_inr"] = usd_to_inr(bland_total + openai_total)
            stats["today_cost_inr"] = usd_to_inr(stats["today_cost"])
            stats["monthly_cost_inr"] = usd_to_inr(stats["monthly_cost"])

            await cur.execute("SELECT COUNT(*) as t FROM leads WHERE status = 'converted'")
            converted = int((await cur.fetchone())["t"])
            stats["cost_per_converted"] = (
                round((bland_total + openai_total) / converted, 4) if converted > 0 else 0
            )
            stats["cost_per_converted_inr"] = usd_to_inr(stats["cost_per_converted"])

            return stats


async def get_agent_performance():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("""
                SELECT ac.id, ac.name, ac.language,
                    COUNT(c.id) as total_calls,
                    SUM(c.status = 'completed') as completed_calls,
                    ROUND(AVG(c.duration_seconds), 1) as avg_duration,
                    ROUND(SUM(c.bland_cost + c.openai_cost), 4) as total_cost
                FROM agent_configs ac
                LEFT JOIN calls c ON c.agent_config_id = ac.id
                WHERE ac.is_active = TRUE
                GROUP BY ac.id, ac.name, ac.language
                ORDER BY total_calls DESC
            """)
            rows = [dict(r) for r in await cur.fetchall()]
            for row in rows:
                row["total_cost"] = usd_to_inr(row.get("total_cost") or 0)
            return rows


async def get_daily_costs(days=7):
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            await cur.execute("""
                SELECT DATE(created_at) as day,
                    ROUND(SUM(bland_cost), 4) as bland_cost,
                    ROUND(SUM(openai_cost), 4) as openai_cost,
                    ROUND(SUM(bland_cost + openai_cost), 4) as total_cost,
                    COUNT(*) as call_count
                FROM calls
                WHERE created_at >= DATE_SUB(CURDATE(), INTERVAL %s DAY)
                GROUP BY DATE(created_at) ORDER BY day ASC
            """, (days,))
            rows = [dict(r) for r in await cur.fetchall()]
            for row in rows:
                row["bland_cost"] = usd_to_inr(row.get("bland_cost") or 0)
                row["openai_cost"] = usd_to_inr(row.get("openai_cost") or 0)
                row["total_cost"] = usd_to_inr(row.get("total_cost") or 0)
            return rows


async def get_dashboard_stats():
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.cursor(aiomysql.DictCursor) as cur:
            stats = {}
            for label, query in [
                ("total_calls", "SELECT COUNT(*) as t FROM calls"),
                ("completed_calls", "SELECT COUNT(*) as t FROM calls WHERE status='completed'"),
                ("outbound_calls", "SELECT COUNT(*) as t FROM calls WHERE direction='outbound'"),
                ("inbound_calls", "SELECT COUNT(*) as t FROM calls WHERE direction='inbound'"),
                ("total_leads", "SELECT COUNT(*) as t FROM leads"),
                ("interested_leads", "SELECT COUNT(*) as t FROM leads WHERE status='interested'"),
                ("demo_booked", "SELECT COUNT(*) as t FROM leads WHERE status='demo_booked'"),
                ("converted_leads", "SELECT COUNT(*) as t FROM leads WHERE status='converted'"),
                ("dnd_leads", "SELECT COUNT(*) as t FROM leads WHERE dnd=TRUE"),
                ("active_campaigns", "SELECT COUNT(*) as t FROM campaigns WHERE status='running'"),
            ]:
                await cur.execute(query)
                stats[label] = (await cur.fetchone())["t"]

            await cur.execute("SELECT COALESCE(AVG(duration_seconds),0) as a FROM calls WHERE status='completed'")
            stats["avg_duration"] = round(float((await cur.fetchone())["a"]), 1)

            stats["today_cost"] = await get_today_cost()
            stats["monthly_cost"] = await get_monthly_cost()
            stats["today_cost_inr"] = usd_to_inr(stats["today_cost"])
            stats["monthly_cost_inr"] = usd_to_inr(stats["monthly_cost"])

            return stats
