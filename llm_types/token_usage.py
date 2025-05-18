# Source: https://www.promptfoo.dev/docs/providers/python/
from typing import TypedDict


class TokenUsage(TypedDict):
    total: int
    prompt: int
    completion: int
