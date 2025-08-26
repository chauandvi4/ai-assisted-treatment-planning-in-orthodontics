# Source: https://www.promptfoo.dev/docs/providers/python/
from typing import Optional, List, TypedDict

from llm_types.token_usage import TokenUsage


class ProviderEmbeddingResponse(TypedDict):
    embedding: List[float]
    tokenUsage: Optional[TokenUsage]
    cached: Optional[bool]
