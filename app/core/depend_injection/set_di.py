from app.managers import AdminManager, PasswordManager

from .keys import DependInjectionKeys

def _get_db_session(**kwargs):
    if DependInjectionKeys.DB_SESSION.value not in kwargs:
        raise ValueError('Database session does not exist!')
    return kwargs.get(DependInjectionKeys.DB_SESSION.value)

async def set_admin_manager(data: dict, **kwargs):
    db_session = _get_db_session(**kwargs)

    return AdminManager(db_session)

async def set_password_manager(data: dict, **kwargs):
    db_session = _get_db_session(**kwargs)

    return PasswordManager(db_session)
