import asyncio


from app.core import init_bot
from app.handlres import router


async def main():
    bot, dp = await init_bot()

    dp.include_routers(router)

    print('Start Bot!')
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())