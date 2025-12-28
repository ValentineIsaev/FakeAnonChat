from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.configs import sqlite_settings

engine = create_async_engine(url=sqlite_settings.DB_URL)
SessionLocal = async_sessionmaker(engine, class_=AsyncSession)
