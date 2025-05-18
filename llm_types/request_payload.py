from typing import List

from pydantic import BaseModel

from .message import Message


class RequestPayload(BaseModel):
    model: str
    messages: List[Message]
