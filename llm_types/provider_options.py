# Source: https://www.promptfoo.dev/docs/providers/python/
from typing import Any, Dict, Optional

__all__ = ["ProviderOptions"]


class ProviderOptions:
    id: Optional[str]
    config: Optional[Dict[str, Any]]
