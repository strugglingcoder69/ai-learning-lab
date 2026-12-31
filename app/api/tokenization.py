from fastapi import APIRouter, HTTPException
from app.schemas.tokenization import TokenizeRequest, TokenizeResponse
from app.services.tokenizer_service import TokenizerService

router = APIRouter(prefix="/tokenization", tags=["Tokenization"])
service = TokenizerService()

@router.post("/tokenize", response_model=TokenizeResponse)
def tokenize_text(payload: TokenizeRequest):
    try:
        tokens = service.tokenize(payload.text, payload.method)
        return TokenizeResponse(
            method=payload.method,
            tokens=tokens,
            token_count=len(tokens),
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))