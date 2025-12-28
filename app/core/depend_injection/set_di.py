from app.managers import ChatManager, SettingManager


def set_chat_manager(data: dict):
    db_session = data.get('db_session')

    return ChatManager(db_session)

def set_setting_manager(data: dict):
    db_session = data.get('db_session')

    return SettingManager(db_session)
