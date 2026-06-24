from dataclasses import dataclass


@dataclass(init=False, frozen=True)
class MimeResponse:
    success: bool = False
    is_text: bool = False
    description: str = "unknown"
    mime_type: str = "n/a"
    score: float = -1.0

    def __init__(
        self,
        success: bool,
        is_text: bool,
        description: str,
        mime_type: str,
        score: float,
    ):
        object.__setattr__(self, "success", success)
        object.__setattr__(self, "is_text", is_text)
        object.__setattr__(self, "description", description)
        object.__setattr__(self, "mime_type", mime_type)
        object.__setattr__(self, "score", round(score, 3))
