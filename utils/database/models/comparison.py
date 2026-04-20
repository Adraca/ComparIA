from datetime import datetime
from typing import TYPE_CHECKING, Annotated

from sqlalchemy.dialects.postgresql import JSONB, TIMESTAMP
from sqlmodel import Field, Relationship, SQLModel, String

from ..constants import ArchivedReason, CustomLLMSelection, SelectionMode

if TYPE_CHECKING:
    from .turn import Turn


class Comparison(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    created_at: Annotated[
        datetime, Field(default_factory=datetime.now, sa_type=TIMESTAMP)
    ]
    updated_at: Annotated[
        datetime, Field(default_factory=datetime.now, sa_type=TIMESTAMP)
    ]
    session_hash: str
    ip: str  # WARNING: PII
    visitor_id: str | None
    cohorts: str | None

    llm_id_a: str
    llm_id_b: str
    turns: list["Turn"] = Relationship(back_populates="comparison")
    mode: Annotated[SelectionMode, Field(sa_type=String)]
    custom_models_selection: Annotated[CustomLLMSelection, Field(sa_type=JSONB)]

    # LLM analyze metadata
    llm_analyze_failed: bool
    contains_pii: bool | None
    contains_spam: bool | None
    short_summary: str | None
    keywords: Annotated[list[str] | None, Field(sa_type=JSONB)]
    categories: Annotated[list[str] | None, Field(sa_type=JSONB)]
    languages: Annotated[list[str] | None, Field(sa_type=JSONB)]

    # pii_analyzed BOOLEAN DEFAULT FALSE
    # conversation_a_pii_removed JSONB
    # conversation_b_pii_removed JSONB

    # analyze metadata
    archived: bool | None
    archived_reason: Annotated[ArchivedReason | None, Field(sa_type=String)]
    archived_at: datetime | None

    # error: ErrorDetails | None = None
