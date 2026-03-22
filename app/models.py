from decimal import Decimal
from pydantic import BaseModel
from datetime import date


class EntryCreate(BaseModel):
    item: str
    price: Decimal
    category: str
    reason: str
    date: date

class Entry(EntryCreate):
    id: int

