from sqlalchemy.ext.asyncio import AsyncSession
from database.models import async_session
from database.models import User, Admin, Superadmin, Waiting_admin
from sqlalchemy import select, update
from aiogram.types import Message, message


async def set_user(tg_id, name, user_name):
    async with async_session() as sesion:
        user = await sesion.scalar(select(User).where(User.tg_id == tg_id, User.name == name, User.user_name == user_name))
        if not user:
            sesion.add(User(tg_id=tg_id, name=name, user_name=user_name))
            await sesion.commit()


async def set_admin(user_id,  user_name, status):
    async with async_session() as sesion:
        admin = await sesion.scalar(select(Admin).where(Admin.user_id == user_id, Admin.user_name == user_name, Admin.status == status))
        if not admin and status != 'waiting':
            sesion.add(Admin(user_id=user_id, user_name=user_name, status=status))
            await sesion.commit()

async def set_superadmin(user_id,  user_name, status):
    async with async_session() as sesion:
        superadmin = await sesion.scalar(select(Superadmin).where(Superadmin.user_id == user_id, Superadmin.user_name == user_name, Superadmin.status == status))
        if not superadmin:
            sesion.add(Superadmin(user_id=user_id, user_name=user_name, status='superadmin'))
            await sesion.commit()

async def get_superadmin():
    async with async_session() as sesion:
        result = await sesion.execute(select(Superadmin.user_id).where(Superadmin.status == 'superadmin'))
        return result.scalars().all()

async def get_user():
    async with async_session() as sesion:
        result = await sesion.execute(select(User.tg_id))
        return result.scalars().all()


async def get_admin():
    async with async_session() as sesion:
        result = await sesion.execute(select(Admin.user_id).where(Admin.status == 'admin'))
        return result.scalars().all()


async def get_waiting():
    async with async_session() as sesion:
        result = await sesion.execute(select(Waiting_admin).where(Waiting_admin.status == 'waiting'))
        return result.scalars().all()


async def set_status(user_id,  user_name, status):
    async with async_session() as sesion:
        user_waitting = await sesion.scalar(select(Waiting_admin).where(Waiting_admin.user_id == user_id, Waiting_admin.user_name == user_name))
        if not user_waitting:
            sesion.add(Waiting_admin(user_id=user_id, user_name=user_name, status=status))
            await sesion.commit()

async def update(user_object):
    async with async_session() as sesion:
        user_object.status = 'admin'
        await sesion.merge(user_object)
        await sesion.commit()
        return user_object


async def delete(object):
    async with async_session() as sesion:
        await sesion.delete(object)
        await sesion.commit()
    await sesion.close()
