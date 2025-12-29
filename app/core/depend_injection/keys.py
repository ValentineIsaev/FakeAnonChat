from enum import Enum


class DependInjectionKeys(Enum):
    DB_SESSION = 'db_session'
    ADMIN_MANAGER = 'admin_manager'
    PASSWORD_MANAGER = 'password_manager'
