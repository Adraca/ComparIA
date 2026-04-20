from typing import Annotated, Literal

from sqlmodel import Field, SQLModel, String


class LLMMessage(SQLModel, table=True):
    __tablename__ = "llm_message"
    id: int | None = Field(default=None, primary_key=True)
    role: Annotated[Literal["assistant"], Field(sa_type=String)] = "assistant"

    pos: Annotated[LLMPos, Field(sa_type=String)]

    content: str
    reasoning_content: str | None = None

    # # preferences
    # useful: bool
    # complete: bool
    # creative: bool
    # clear_formatting: bool
    # incorrect: bool
    # superficial: bool
    # instructions_not_followed: bool
    # # or
    keyword_annotations: Annotated[
        list[PositivePref] | list[NegativePref], Field(sa_type=JSONB)
    ] = []
    custom_annotation: StrOrNone = None

    generation_id: str
    tokens: int
    duration: float
    is_cached: bool
