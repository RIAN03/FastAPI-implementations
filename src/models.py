from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    """
    Data sent by the client
    """

    message: str = Field(
        min_length=1,
        max_length=2000
    )

    temperature: float = Field(
        default=0.7,
        ge=0,
        le=2
    )


class ChatResponse(BaseModel):
    """
    Data sent back to the client
    """

    answer: str
    model: str
    cached: bool = False