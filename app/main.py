import asyncio

from aiogram import Dispatcher

from app.core import init_bot
from app.types.storage import redis_storage
from app.handlres import router

async def main():
    dp = Dispatcher(storage=redis_storage)
    # dp = Dispatcher()
    bot = await init_bot(dp)

    dp.include_routers(router)

    print('Start Bot!')
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())