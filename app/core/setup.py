from aiogram import Bot, Dispatcher

from .depend_injection import DIMiddleware, set_setting_manager, set_chat_manager

from app.configs import bot_settings
from app.storage.sqlite.core import SessionLocal

async def set_db_session(dp: Dispatcher):
    async with SessionLocal() as session:
        dp['db_session'] = session

def set_depend_injection(dp: Dispatcher):
    di_middleware = DIMiddleware(chat_manager=set_chat_manager,
                                 setting_manager=set_setting_manager)

    dp.message.middleware(di_middleware)
    dp.callback_query.middleware(di_middleware)

async def init_bot(dp: Dispatcher) -> Bot:
    await set_db_session(dp)
    set_depend_injection(dp)

    return Bot(bot_settings.BOT_TOKEN.get_secret_value())