from typing import Annotated, Literal

from sqlmodel import Field, SQLModel, String


class SystemMessage(SQLModel, table=True):
    __tablename__ = "system_message"

    id: int | None = Field(default=None, primary_key=True)
    role: Annotated[Literal["system"], Field(sa_type=String)] = "system"
    content: str
