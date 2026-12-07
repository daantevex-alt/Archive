import uuid

from pydantic import BaseModel, ConfigDict


class EntryCreate(BaseModel):
    name: str
    category: str
    content: str
    user_id: uuid.UUID


class EntryResponse(BaseModel):
    id: uuid.UUID
    name: str
    category: str
    content: str
    model_config = ConfigDict(from_attributes=True)
