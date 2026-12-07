import uuid

from fastapi import APIRouter, Depends

from app.dependecies import get_entry_service
from app.schemas.schemas_entries import EntryCreate, EntryResponse
from app.services.entries_service import EntryService

router = APIRouter()


@router.post("/create_entry", response_model=EntryResponse, status_code=201)
async def create_entry(
    entry_create: EntryCreate, entry_service: EntryService = Depends(get_entry_service)
):
    return await entry_service.create_entry(entry_create)


@router.get("/get_entries", response_model=list[EntryResponse])
async def get_entries(
    user_id: uuid.UUID,
    entry_service: EntryService = Depends(get_entry_service),
) -> list[EntryResponse]:
    return await entry_service.get_entriesю(user_id)
