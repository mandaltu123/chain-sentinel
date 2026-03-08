import asyncio
from typing import List

from backend.config import OPENAI_API_KEY

try:
    from openai import OpenAI
except Exception:  # pragma: no cover
    OpenAI = None


async def explain_findings(findings: List[str]) -> str:
    if not findings:
        return "No major risk indicators were detected in the analysis."
    if not OPENAI_API_KEY or OpenAI is None:
        return "Risk indicators: " + ", ".join(findings) + "."

    client = OpenAI(api_key=OPENAI_API_KEY)
    prompt = (
        "You are a blockchain security analyst. Explain the following findings "
        "in 2-3 concise sentences for a non-technical audience: "
        + ", ".join(findings)
        + "."
    )

    def _call() -> str:
        response = client.responses.create(model="gpt-4o-mini", input=prompt)
        return response.output_text.strip()

    return await asyncio.to_thread(_call)
