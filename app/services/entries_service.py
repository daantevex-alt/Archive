import uuid

from app.db.unit_of_work import UnitOfWork
from app.models.models import Entry
from app.schemas.schemas_entries import EntryCreate, EntryResponse


class EntryService:
    def __init__(self, unit_of_work: UnitOfWork):
        self.unit_of_work = unit_of_work

    async def create_entry(self, entry: EntryCreate) -> EntryResponse:
        async with self.unit_of_work as uow:
            created_entry = Entry(
                name=entry.name,
                content=entry.content,
                category=entry.category,
                user_id=entry.user_id,
            )

            saved_entry = await uow.entry_repository.create(created_entry)
            return EntryResponse.model_validate(saved_entry)

    async def get_entries(self, user_id: uuid.UUID) -> list[EntryResponse]:
        async with self.unit_of_work as uow:
            entries = await uow.entry_repository.get_all_entries_by_user_id(user_id)
            if not entries:
                return []
            return [EntryResponse.model_validate(entry) for entry in entries]
