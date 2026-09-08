"""Agent routes — CRUD for companies, products, target customers, agent configs."""

from fastapi import APIRouter, HTTPException
from app.models.schemas import (
    CreateCompanyRequest, CreateProductRequest, CreateTargetCustomerRequest,
    CreateAgentConfigRequest,
)
from app.services import database
from app.services.ai.agent_builder import auto_generate_agent_config

router = APIRouter()


# ── Companies ─────────────────────────────────────────────────

@router.get("/api/companies")
async def list_companies():
    return {"companies": await database.get_companies()}


@router.post("/api/companies")
async def create_company(req: CreateCompanyRequest):
    cid = await database.insert_company(
        req.name, req.description, req.website, req.location, req.contact_info,
    )
    return {"id": cid, "status": "created"}


@router.get("/api/companies/{company_id}")
async def get_company(company_id: int):
    c = await database.get_company(company_id)
    if not c:
        raise HTTPException(404, "Company not found")
    return c


# ── Products ──────────────────────────────────────────────────

@router.get("/api/products")
async def list_products(company_id: int = None):
    return {"products": await database.get_products(company_id)}


@router.post("/api/products")
async def create_product(req: CreateProductRequest):
    pid = await database.insert_product(
        req.company_id, req.name, req.description, req.features,
        req.benefits, req.pricing, req.demo_info,
    )
    return {"id": pid, "status": "created"}


# ── Target Customers ──────────────────────────────────────────

@router.get("/api/target-customers")
async def list_targets(company_id: int = None):
    return {"targets": await database.get_target_customers(company_id)}


@router.post("/api/target-customers")
async def create_target(req: CreateTargetCustomerRequest):
    tid = await database.insert_target_customer(
        req.company_id, req.industry, req.business_size,
        req.location, req.profile_description,
    )
    return {"id": tid, "status": "created"}


# ── Agent Configs ─────────────────────────────────────────────

@router.get("/api/agents")
async def list_agents(company_id: int = None):
    return {"agents": await database.get_agent_configs(company_id)}


@router.get("/api/agents/{config_id}")
async def get_agent(config_id: int):
    a = await database.get_agent_config(config_id)
    if not a:
        raise HTTPException(404, "Agent config not found")
    return a


@router.post("/api/agents")
async def create_agent(req: CreateAgentConfigRequest):
    aid = await database.insert_agent_config(
        req.company_id, req.name, req.product_id, req.target_customer_id,
        req.language, req.tone, req.opening_script, req.questions,
        req.objection_handling, req.closing_script, req.rules,
        req.conversation_flow, req.bland_voice,
    )
    return {"id": aid, "status": "created"}


@router.post("/api/agents/auto-generate")
async def auto_generate_agent(company_id: int, product_id: int,
                               target_customer_id: int = None,
                               language: str = "en", tone: str = "professional"):
    config = await auto_generate_agent_config(
        company_id, product_id, target_customer_id, language, tone,
    )
    if not config:
        raise HTTPException(400, "Could not generate config. Check company/product IDs.")

    aid = await database.insert_agent_config(
        company_id=company_id,
        product_id=product_id,
        target_customer_id=target_customer_id,
        **config,
    )
    return {"id": aid, "status": "auto_generated", "config": config}
