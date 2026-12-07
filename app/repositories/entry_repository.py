from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.models import Entry


class EntryRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_entry_by_id(self, entry_id) -> Entry | None:
        stmt = select(Entry).where(Entry.id == entry_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def create(self, entries: Entry) -> Entry | None:
        self.session.add(entries)
        await self.session.flush()
        await self.session.refresh(entries)
        return entries

    async def get_all_entries_by_user_id(self, user_id) -> list[Entry]:
        stmt = select(Entry).where(Entry.user_id == user_id)
        result = await self.session.execute(stmt)
        return result.scalars().all()
