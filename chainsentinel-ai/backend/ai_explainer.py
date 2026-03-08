import asyncio
from typing import List

from .config import OPENAI_API_KEY

try:
    from openai import OpenAI
except Exception:  # pragma: no cover
    OpenAI = None


async def generate_explanation(issues: List[str], risk_level: str) -> str:
    if not OPENAI_API_KEY or OpenAI is None:
        if not issues:
            return "No obvious red flags detected from heuristic analysis."
        return (
            f"Risk level {risk_level}. Heuristic signals include: "
            + ", ".join(issues)
            + "."
        )

    client = OpenAI(api_key=OPENAI_API_KEY)

    prompt = (
        "You are a blockchain security analyst. Provide a concise explanation "
        "(2-3 sentences) for why this contract appears risky. "
        f"Risk level: {risk_level}. Issues: {', '.join(issues)}."
    )

    def _call() -> str:
        response = client.responses.create(
            model="gpt-4o-mini",
            input=prompt,
        )
        return response.output_text.strip()

    return await asyncio.to_thread(_call)
