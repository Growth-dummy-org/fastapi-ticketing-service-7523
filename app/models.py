from pydantic import BaseModel


class Ticketing(BaseModel):
    id: int
    name: str
    done: bool = False
    notes: str | None = None
