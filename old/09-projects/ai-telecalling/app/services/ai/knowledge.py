"""Knowledge retrieval — fetches FAQ, objection handling, scripts for an agent."""

from app.services import database


async def build_knowledge_block(agent_config_id: int) -> str:
    entries = await database.get_knowledge(agent_config_id)
    if not entries:
        return ""

    sections = {}
    for e in entries:
        cat = e["category"]
        if cat not in sections:
            sections[cat] = []
        sections[cat].append(f"Q: {e['question']}\nA: {e['answer']}")

    parts = []
    for cat, items in sections.items():
        label = cat.replace("_", " ").title()
        parts.append(f"--- {label} ---\n" + "\n\n".join(items))

    return "\n\n".join(parts)
