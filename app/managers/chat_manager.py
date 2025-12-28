from sqlalchemy.ext.asyncio import AsyncSession

from .setting_manager import SettingManager
from .dto import AdminData

from app.types.storage import AdminRepo, AdminsBase



class ChatManager:
    def __init__(self, session: AsyncSession):
        self._admin_repo = AdminRepo(session)

    def __model_to_dto(self, *models: AdminsBase) -> tuple[AdminData, ...]:
        return SettingManager.admin_model_to_dto(*models)

    async def get_recipients_chat_ids(self) -> tuple[int, ...]:
        admins = await self._admin_repo.get_all()
        dto = self.__model_to_dto(*admins)

        return tuple(admin.chat_id for admin in dto)
