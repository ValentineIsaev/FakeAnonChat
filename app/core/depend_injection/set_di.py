from app.managers import AdminManager, PasswordManager
from app.storage.sqlite.core import SessionLocal

from .keys import DependInjectionKeys

async def set_db_session(data: dict):
    async with SessionLocal() as session:
        return session


async def set_admin_manager(data: dict):
    db_session = data.get(DependInjectionKeys.DB_SESSION.value)

    return AdminManager(db_session)

async def set_password_manager(data: dict):
    db_session = data.get(DependInjectionKeys.DB_SESSION.value)

    return PasswordManager(db_session)
