from aiogram.filters import BaseFilter
from aiogram.types import CallbackQuery

class CallbackFilter(BaseFilter):
    def __init__(self, callback: str):
        self._callback = callback


    async def __call__(self, cb: CallbackQuery):
        return self._callback == cb.data or cb.data.startswith(self._callback)
