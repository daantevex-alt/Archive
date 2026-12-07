import uuid

from sqlalchemy import ForeignKey, String, Uuid
from sqlalchemy.orm import DeclarativeBase, MappedColumn, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"
    id: MappedColumn[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    name: MappedColumn[str] = mapped_column(String(24), nullable=False)
    email: MappedColumn[str] = mapped_column(String(255), nullable=False, unique=True)
    password: MappedColumn[str] = mapped_column(String(255), nullable=False)
    age: MappedColumn[int] = mapped_column(nullable=False)

    entry = relationship("Entry", back_populates="user")


class Entry(Base):
    __tablename__ = "entries"
    id: MappedColumn[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id: MappedColumn[uuid.UUID] = mapped_column(
        ForeignKey("users.id"), nullable=False
    )
    name: MappedColumn[str] = mapped_column(String(24), nullable=False)
    category: MappedColumn[str] = mapped_column(String(24), nullable=False)
    content: MappedColumn[str] = mapped_column(String(255), nullable=False)

    user = relationship("User", back_populates="entry")
