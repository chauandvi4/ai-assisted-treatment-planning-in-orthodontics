from pydantic import BaseModel

__all__ = ['CompletionTokensDetails']


class CompletionTokensDetails(BaseModel):
    reasoning_tokens: int
    accepted_prediction_tokens: int
    rejected_prediction_tokens: int
