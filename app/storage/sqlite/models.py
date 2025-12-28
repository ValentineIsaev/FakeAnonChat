from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import BigInteger

class Base(DeclarativeBase):
    pass

class AdminsBase(Base):
    __tablename__ = 'Admins'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger)
    chat_id: Mapped[int] = mapped_column(BigInteger)

class PasswordBase(Base):
    __tablename__ = 'Password'

    id: Mapped[int] = mapped_column(primary_key=True)
    password: Mapped[str]
