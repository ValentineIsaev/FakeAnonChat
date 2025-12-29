from aiogram.dispatcher.middlewares.base import BaseMiddleware
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession

from .keys import DependInjectionKeys

class DIMiddleware(BaseMiddleware):
    def __init__(self, **di):
        self._di = di

    async def __call__(self, handler, event, data):
        for name, set_injection in self._di.items():
            data[name] = set_injection(data)

        return await handler(event, data)


class DBSessionMiddleWare(BaseMiddleware):
    def __init__(self, session_local: async_sessionmaker[AsyncSession]):
        self._factory = session_local

    async def __call__(self, handler, event, data):
        async with self._factory() as session:
            data[DependInjectionKeys.DB_SESSION.value] = session
            await handler (event, data)
