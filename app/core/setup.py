from aiogram import Bot, Dispatcher
from aiogram.dispatcher.middlewares.base import BaseMiddleware

from .depend_injection import (DIMiddleware, set_admin_manager, set_password_manager, DBSessionMiddleWare,
                               DependInjectionKeys)

from app.configs import bot_settings

from app.storage.sqlite.core import SessionLocal
from app.storage.redis.core import redis_storage

def _set_middleware(dp: Dispatcher, middleware: BaseMiddleware):
    dp.message.middleware(middleware)
    dp.callback_query(middleware)

def set_depend_injection(dp: Dispatcher):
    di_middleware = DIMiddleware(**{DependInjectionKeys.ADMIN_MANAGER.value: set_admin_manager,
                                    DependInjectionKeys.PASSWORD_MANAGER.value: set_password_manager})

    db_session_middleware = DBSessionMiddleWare(SessionLocal)

    _set_middleware(dp, db_session_middleware)
    _set_middleware(dp, di_middleware)

async def init_bot() -> tuple[Bot, Dispatcher]:
    dp = Dispatcher(storage=redis_storage)
    set_depend_injection(dp)

    return Bot(bot_settings.BOT_TOKEN.get_secret_value()), dp