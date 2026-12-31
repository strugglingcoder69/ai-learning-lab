from pydantic import BaseModel

class TokenizeRequest(BaseModel):
    text: str
    method: str = "whitespace"  # Extend later: "bpe", "tiktoken", etc.

class TokenizeResponse(BaseModel):
    method: str
    tokens: list[str]
    token_count: int