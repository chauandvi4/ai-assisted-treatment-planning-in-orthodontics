# Source: https://www.promptfoo.dev/docs/providers/python/
from typing import List, Optional, Union, Dict, Any

from .token_usage import TokenUsage


class ProviderResponse:
    output: Optional[Union[str, Dict[str, Any]]]
    error: Optional[str]
    tokenUsage: Optional[TokenUsage]
    cost: Optional[float]
    cached: Optional[bool]
    logProbs: Optional[List[float]]
