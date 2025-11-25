from sqlalchemy import BigInteger, VARCHAR, ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, MappedColumn, mapped_column, relationship
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine

engine = create_async_engine(url='sqlite+aiosqlite:///db.sqlite3')

async_session = async_sessionmaker(engine)

class Base(AsyncAttrs, DeclarativeBase):
    pass

class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    tg_id = mapped_column(BigInteger)
    name: Mapped[str] = mapped_column(String(25))
    user_name: Mapped[str] = mapped_column(String(25))


class Admin(Base):
    __tablename__ = 'admins'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id = mapped_column(BigInteger)
    user_name: Mapped[str] = mapped_column(String(25))
    status: Mapped[str] = mapped_column(String(25))

    # def __repr__(self) -> str:
    #     return f"Admin(id={self.user_id}, name={self.user_name}, status={self.status})"

class Superadmin(Base):
    __tablename__ = 'Superadmin'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id = mapped_column(BigInteger)
    user_name: Mapped[str] = mapped_column(String(25))
    status: Mapped[str] = mapped_column(String(25))

class Waiting_admin(Base):
    __tablename__ = 'waiting_admin'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id = mapped_column(BigInteger)
    user_name: Mapped[str] = mapped_column(String(25))
    status: Mapped[str] = mapped_column(String(25))

    def __repr__(self) -> str:
        return f"Waiting_admin(id={self.user_id}, name={self.user_name}, status={self.status})"

async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
