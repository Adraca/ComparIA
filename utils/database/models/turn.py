from typing import TYPE_CHECKING, Annotated

from sqlmodel import Field, Relationship, SQLModel, String

from ..constants import TurnChoice

if TYPE_CHECKING:
    from .comparison import Comparison
    from .messages import LLMMessage, SystemMessage, UserMessage


class Turn(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    choice: Annotated[TurnChoice | None, Field(sa_type=String)]
    user_msg: "UserMessage" = Relationship(sa_relationship_kwargs={"uselist": False})

    # a
    system_msg_a_id: int | None = Field(
        default=None, foreign_key="system_message.id", unique=True
    )
    system_msg_a: "SystemMessage" = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[Turn.system_msg_a_id]"}
    )
    llm_msg_a_id: int | None = Field(
        default=None, foreign_key="llm_message.id", unique=True
    )
    llm_msg_a: "LLMMessage" = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[Turn.llm_msg_a_id]"}
    )

    # b
    system_msg_b_id: int | None = Field(
        default=None, foreign_key="system_message.id", unique=True
    )
    system_msg_b: "SystemMessage" = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[Turn.system_msg_b_id]"}
    )
    llm_msg_b_id: int | None = Field(
        default=None, foreign_key="llm_message.id", unique=True
    )
    llm_msg_b: "LLMMessage" = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[Turn.llm_msg_b_id]"}
    )

    comparison_id: Annotated[int | None, Field(foreign_key="comparison.id")]
    comparison: "Comparison" = Relationship(back_populates="turns")

    # error: ErrorDetails | None = None
