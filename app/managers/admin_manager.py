from sqlalchemy.ext.asyncio import AsyncSession

from .dto import AdminData

from app.types.storage import AdminRepo, AdminsBase



class AdminManager:
    def __init__(self, session: AsyncSession):
        self._admin_repo = AdminRepo(session)

    def __model_to_dto(self, *models: AdminsBase) -> tuple[AdminData, ...]:
        return tuple(AdminData(user_id=model.user_id,
                               chat_id=model.chat_id,
                               table_id=model.id) for model in models)

    def __dto_to_model(self, *admins: AdminData) -> tuple[AdminsBase, ...]:
        return tuple(AdminsBase(user_id=admin.user_id,
                                chat_id=admin.chat_id) for admin in admins)

    async def get_recipients_chat_ids(self) -> tuple[int, ...]:
        admins = await self._admin_repo.get_all()
        dto = self.__model_to_dto(*admins)

        return tuple(admin.chat_id for admin in dto)

    async def create_admin(self, admin: AdminData):
        pass

    async def delete_admin(self, admin: AdminData):
        pass
