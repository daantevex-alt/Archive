from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import session_factory
from app.db.unit_of_work import UnitOfWork
from app.services.entries_service import EntryService
from app.services.user_service import UserService


async def get_session():
    async with session_factory() as session:
        yield session


async def get_unit_of_work(
    session: AsyncSession = Depends(get_session),
) -> UnitOfWork:
    return UnitOfWork(session)


async def get_user_service(
    unit_of_work: UnitOfWork = Depends(get_unit_of_work),
) -> UserService:
    return UserService(unit_of_work=unit_of_work)


async def get_entry_service(
    unit_of_work: UnitOfWork = Depends(get_unit_of_work),
) -> EntryService:
    return EntryService(unit_of_work=unit_of_work)
