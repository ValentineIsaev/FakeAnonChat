from aiogram.dispatcher.middlewares.base import BaseMiddleware
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession

from .keys import DependInjectionKeys

class DIMiddleware(BaseMiddleware):
    def __init__(self, session_factory: async_sessionmaker[AsyncSession], **di):
        self._di = di
        self._session_factory = session_factory

    async def __call__(self, handler, event, data):
        async with self._session_factory() as session:
            for name, set_injection in self._di.items():
                data[name] = set_injection(data, **{DependInjectionKeys.DB_SESSION.value: session})

            return await handler(event, data)
