from dataclasses import dataclass

@dataclass
class PasswordData:
    password: str


@dataclass
class AdminData:
    user_id: int
    chat_id: int
    table_id: int = None

