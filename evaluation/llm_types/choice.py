from typing import Optional

from pydantic import BaseModel

from .message import Message

__all__ = ["Choice"]


class Choice(BaseModel):
    index: int
    logprobs: Optional[dict]
    finish_reason: str
    message: Message
