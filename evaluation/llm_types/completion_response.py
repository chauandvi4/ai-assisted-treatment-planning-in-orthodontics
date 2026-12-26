from typing import List

from pydantic import BaseModel

from .choice import Choice
from .usage import Usage

__all__ = ["CompletionResponse"]


class CompletionResponse(BaseModel):
    id: str
    created: int
    model: str
    choices: List[Choice]
    object: str
    usage: Usage
