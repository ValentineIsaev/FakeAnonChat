from typing import Callable

from aiogram.dispatcher.middlewares.base import BaseMiddleware

class DIMiddleware(BaseMiddleware):
    def __init__(self, **di):
        self._di = di

    async def __call__(self, handler, event, data):
        for name, set_injection in self._di.items():
            data[name] = set_injection(data)

        return await handler(event, data)
