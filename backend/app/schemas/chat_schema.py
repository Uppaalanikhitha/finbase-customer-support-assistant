from pydantic import BaseModel, Field, field_validator


class ChatRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=1,
        max_length=2000
    )

    conversation_id: str | None = Field(
        default=None,
        max_length=100
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value):

        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty")

        return value


class SourceCitation(BaseModel):

    source_id: int
    document: str
    page: int
    section: str
    policy_references: list[str] = Field(default_factory=list)
    chunk_index: int | None = None
    similarity: float | None = None
    excerpt: str


class ChatResponse(BaseModel):

    conversation_id: str
    question: str
    rewritten_question: str
    answer: str
    supported: bool
    sources: list[SourceCitation] = Field(default_factory=list)