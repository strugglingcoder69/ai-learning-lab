class TokenizerService:
    def tokenize(self, text: str, method: str = "whitespace") -> list[str]:
        if method == "whitespace":
            return text.split()
        if method == "character":
            return list(text)
        raise ValueError(f"Unsupported tokenization method: {method}")
