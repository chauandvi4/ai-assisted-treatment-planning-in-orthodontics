# Source: https://www.promptfoo.dev/docs/providers/python/
from typing import Any, Dict, Optional, TypedDict

from llm_types.token_usage import TokenUsage


class ProviderClassificationResponse(TypedDict):
    classification: Dict[str, Any]
    tokenUsage: Optional[TokenUsage]
    cached: Optional[bool]
