from pydantic import BaseModel

__all__ = ["Message"]


class Message(BaseModel):
    content: str
    role: str
