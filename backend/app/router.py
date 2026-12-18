from enum import Enum

class ModelType(str, Enum):
    GPT = "gpt"
    CLAUDE = "claude"
    DEEPSEEK = "deepseek"
    LOCAL = "local"

def route_question(question: str) -> ModelType:
    q = question.lower()
    if any(word in q for word in ["code", "كود", "برمجة", "python", "function"]):
        return ModelType.DEEPSEEK
    if any(word in q for word in ["write", "اكتب", "story", "قصة", "essay"]):
        return ModelType.CLAUDE
    if any(word in q for word in ["math", "رياضيات", "calculate", "حل"]):
        return ModelType.GPT
    return ModelType.GPT
