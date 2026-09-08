"""Prompts — builds system prompts from agent config + knowledge + state."""

from app.services.ai.conversation import CallState, STATE_DESCRIPTIONS


async def build_system_prompt(agent_config: dict, knowledge_block: str = "",
                               customer_name: str = "the customer") -> str:
    company_info = agent_config.get("company_name", "Our Company")
    product_info = agent_config.get("product_name", "our product")
    tone = agent_config.get("tone", "professional")
    language = agent_config.get("language", "en")

    lang_instruction = _get_language_instruction(language)

    parts = [
        f"You are an AI sales agent for {company_info}.",
        f"You are calling {customer_name} about {product_info}.",
        f"Your tone should be {tone}.",
        "",
        lang_instruction,
        "",
        "## Conversation Flow",
        "",
        "You MUST follow this conversation state machine:",
        "",
    ]

    for state, desc in STATE_DESCRIPTIONS.items():
        parts.append(f"- **{state.value}**: {desc}")

    parts.extend([
        "",
        "Use the `transition_state` tool to move between states.",
        "Only transition when you have enough information or the customer signals a change.",
        "",
    ])

    if agent_config.get("opening_script"):
        parts.extend(["## Opening Script", agent_config["opening_script"], ""])

    if agent_config.get("questions"):
        parts.extend(["## Key Questions to Ask", agent_config["questions"], ""])

    if agent_config.get("objection_handling"):
        parts.extend(["## Objection Handling", agent_config["objection_handling"], ""])

    if agent_config.get("closing_script"):
        parts.extend(["## Closing Script", agent_config["closing_script"], ""])

    if agent_config.get("rules"):
        parts.extend(["## Rules", agent_config["rules"], ""])

    if agent_config.get("conversation_flow"):
        parts.extend(["## Detailed Flow", agent_config["conversation_flow"], ""])

    if knowledge_block:
        parts.extend(["## Knowledge Base", knowledge_block, ""])

    parts.extend([
        "## Response Guidelines",
        "- Be concise. Phone conversations should be brief.",
        "- Mirror the customer's language naturally.",
        "- Never say you are an AI.",
        "- Always be respectful of their time.",
        "- If they ask to be removed from calls, immediately mark DND.",
        "- After the call, your analysis should produce structured data.",
    ])

    return "\n".join(parts)


def _get_language_instruction(language: str) -> str:
    instructions = {
        "en": "Speak naturally in English.",
        "hi": "Hindi mein baat karein, English words naturally mix karein jaise Indians karte hain.",
        "ta": "Tamil-la natural-a pesunga. English words Tamil-la mix pannunga.",
        "te": "Telugu lo natural ga matladandi. English words Telugu lo mix cheyandi.",
        "kn": "Kannada nalli natural aagi maathadi. English words Kannada nalli mix maadi.",
        "ml": "Malayalam natural aayi samsarikku. English words Malayalam-il mix cheyyuka.",
        "mr": "Marathi madhye natural bolaa. English words Marathi madhye mix kara.",
        "gu": "Gujarati ma natural vaato karo. English words Gujarati ma mix karo.",
        "bn": "Bengali te natural kotha bolo. English words Bengali te mix koro.",
        "pa": "Punjabi ch natural gal karo. English words Punjabi ch mix karo.",
    }
    return instructions.get(language, instructions["en"])
