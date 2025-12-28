from typing import TypeVar, Generic

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from .models import AdminsBase, PasswordBase

Model = TypeVar('Model')

class BaseRepo(Generic[Model]):
    def __init__(self, session: AsyncSession, model: Model):
        self._session = session

        self._model = model

    async def get_all(self) -> tuple[Model, ...]:
        stmt = select(self._model)
        result = await self._session.execute(stmt)

        return tuple(result.scalars().all())

class AdminRepo(BaseRepo[AdminsBase]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, AdminsBase)

    async def create_admin(self, user_id: int):
        pass

    async def delete_admin(self, user_id: int):
        pass

    async def is_exist_admin(self, user_id: int) -> bool:
        pass


class PasswordRepo(BaseRepo[PasswordBase]):
    def __init__(self, session: AsyncSession):
        super().__init__(session, PasswordBase)

    async def create_password(self, new_password: PasswordBase):
        pass

    async def get_password(self) -> PasswordBase:
        pass
