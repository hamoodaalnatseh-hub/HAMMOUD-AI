import os
import httpx

OPENAI_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_KEY = os.getenv("ANTHROPIC_API_KEY", "")

async def ask_model(model: str, question: str) -> str:
    if model == "gpt":
        return f"[GPT] Answer to: {question}"
    elif model == "claude":
        return f"[Claude] Answer to: {question}"
    elif model == "deepseek":
        return f"[DeepSeek] Answer to: {question}"
    return f"[HAMMOUD] Answer to: {question}"
