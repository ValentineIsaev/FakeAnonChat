from sqlalchemy.ext.asyncio import AsyncSession

from .dto import PasswordData, AdminData

from app.types.storage import AdminRepo, PasswordRepo, AdminsBase, PasswordBase


class SettingManager:
    def __init__(self, session: AsyncSession):
        self._admin_repo = AdminRepo(session)
        self._setting_repo = PasswordRepo(session)

    @staticmethod
    def admin_model_to_dto(*models: AdminsBase) -> tuple[AdminData, ...]:
        return tuple(AdminData(user_id=model.user_id,
                               chat_id=model.chat_id,
                               table_id=model.id) for model in models)

    def __admin_dto_to_model(self, *admins: AdminData) -> tuple[AdminsBase, ...]:
        return tuple(AdminsBase(user_id=admin.user_id,
                                chat_id=admin.chat_id) for admin in admins)

    def __password_model_to_dto(self, *models: PasswordBase) -> tuple[PasswordData, ...]:
        return tuple(PasswordData(password=model.password) for model in models)

    def __password_dto_to_model(self, password: PasswordData) -> PasswordBase:
        return PasswordBase(password=password.password)

    async def check_password(self, password: PasswordData) -> bool:
        pass

    async def create_admin(self, admin: AdminData):
        pass

    async def new_password(self, password: PasswordData):
        pass

    async def delete_admin(self, admin: AdminData):
        pass
