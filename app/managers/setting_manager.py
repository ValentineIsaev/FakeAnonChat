from sqlalchemy.ext.asyncio import AsyncSession

from .dto import PasswordData

from app.types.storage import PasswordRepo, PasswordBase


class PasswordManager:
    def __init__(self, session: AsyncSession):
        self._setting_repo = PasswordRepo(session)

    def __password_model_to_dto(self, *models: PasswordBase) -> tuple[PasswordData, ...]:
        return tuple(PasswordData(password=model.password) for model in models)

    def __password_dto_to_model(self, password: PasswordData) -> PasswordBase:
        return PasswordBase(password=password.password)

    async def check_password(self, password: PasswordData) -> bool:
        pass

    async def new_password(self, password: PasswordData):
        pass
