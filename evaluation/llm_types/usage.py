from pydantic import BaseModel, Field

from .completion_tokens_detail import CompletionTokensDetails

__all__ = ["Usage"]


class Usage(BaseModel):
    response_token_s: float = Field(float, alias="response_token/s")
    prompt_token_s: float = Field(float, alias="prompt_token/s")
    total_duration: int
    load_duration: int
    prompt_eval_count: int
    prompt_tokens: int
    prompt_eval_duration: int
    eval_count: int
    completion_tokens: int
    eval_duration: int
    approximate_total: str
    total_tokens: int
    completion_tokens_details: CompletionTokensDetails
