from typing import Annotated, Literal

from sqlmodel import Field, SQLModel, String


class UserMessage(SQLModel, table=True):
    __tablename__ = "user_message"
    id: int | None = Field(default=None, primary_key=True)
    role: Annotated[Literal["user"], Field(sa_type=String)] = "user"
    content: str

    turn_id: int | None = Field(default=None, foreign_key="turn.id", unique=True)
