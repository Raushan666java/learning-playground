"""Agent builder — generates complete agent config from company/product info."""

from app.services import database
from app.services.ai.prompts import _get_language_instruction


async def auto_generate_agent_config(company_id: int, product_id: int,
                                      target_customer_id: int = None,
                                      language: str = "en", tone: str = "professional") -> dict:
    company = await database.get_company(company_id)
    product = await database.get_product(product_id)
    if not company or not product:
        return {}

    target = None
    if target_customer_id:
        targets = await database.get_target_customers(company_id)
        target = next((t for t in targets if t["id"] == target_customer_id), None)

    opening = _generate_opening(company, product, language)
    questions = _generate_questions(product, target)
    objections = _generate_objection_handling(product)
    closing = _generate_closing(company, product, language)
    rules = _generate_rules()
    flow = _generate_flow()

    return {
        "name": f"{product['name']} Sales Agent ({language.upper()})",
        "language": language,
        "tone": tone,
        "opening_script": opening,
        "questions": questions,
        "objection_handling": objections,
        "closing_script": closing,
        "rules": rules,
        "conversation_flow": flow,
        "bland_voice": "maya",
    }


def _generate_opening(company: dict, product: dict, language: str) -> str:
    lang_inst = _get_language_instruction(language)
    return (
        f"Greet the customer warmly. Introduce yourself as calling from {company['name']}. "
        f"Mention you're reaching out about {product['name']}. "
        f"Ask if they have a moment to talk. "
        f"{lang_inst} "
        f"Be brief and respectful of their time."
    )


def _generate_questions(product: dict, target: dict = None) -> str:
    parts = [
        "1. What is your current process for managing this?",
        "2. What challenges do you face with your current solution?",
        "3. How many [team members/users] are involved?",
        "4. What would an ideal solution look like for you?",
        "5. Are you actively looking to make a change?",
    ]
    if target:
        parts.append(f"6. Focus on their {target.get('industry', 'industry')} specific needs.")
    return "\n".join(parts)


def _generate_objection_handling(product: dict) -> str:
    return (
        "**Too expensive:** Emphasize ROI and cost savings over time. "
        "Ask what budget they've allocated. Offer a free demo to show value.\n\n"
        "**Not interested:** Ask why. Understand their objection. "
        "Don't push. Offer to follow up at a better time.\n\n"
        "**Already have a solution:** Acknowledge their current tool. "
        "Ask what they wish was better. Position as complementary or superior.\n\n"
        "**Need to talk to boss:** Offer to prepare a summary email. "
        "Ask if you can schedule a brief call with both of them.\n\n"
        "**Bad timing:** Respect their time. Offer a specific callback time."
    )


def _generate_closing(company: dict, product: dict, language: str) -> str:
    return (
        "If interested: Confirm demo/meeting details. Thank them warmly.\n"
        "If not interested: Thank them for their time. Leave the door open.\n"
        "If callback: Confirm the callback date and time.\n"
        "Always end with: 'Thank you for your time, [name]. Have a great day!'"
    )


def _generate_rules() -> str:
    return (
        "- Never reveal you are an AI.\n"
        "- Never make promises about pricing or features not confirmed.\n"
        "- If asked to be put on DND, immediately comply and end the call.\n"
        "- Keep the call under 5 minutes unless the customer is highly engaged.\n"
        "- Don't argue. Be respectful always.\n"
        "- If the customer sounds distressed or angry, end the call politely."
    )


def _generate_flow() -> str:
    return (
        "1. INTRODUCTION: Greet, introduce, ask if they have a moment.\n"
        "2. IDENTIFY: Learn their name, role, company.\n"
        "3. DISCOVER: Understand their current situation and pain points.\n"
        "4. QUALIFY: Assess interest and fit.\n"
        "5. If objections → HANDLE_OBJECTION → back to QUALIFY.\n"
        "6. If interested → BOOK_DEMO.\n"
        "7. If complex → TRANSFER_TO_HUMAN.\n"
        "8. If not interested → end politely."
    )
