# Source: https://www.promptfoo.dev/docs/providers/python/
from typing import Any, Dict, Optional, TypedDict

__all__ = ["ProviderOptions"]


class ProviderOptions(TypedDict):
    id: Optional[str]
    config: Optional[Dict[str, Any]]
