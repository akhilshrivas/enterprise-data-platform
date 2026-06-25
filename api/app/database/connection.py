from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import declarative_base

from app.core.config import settings

# -----------------------------------------------------------------------------
# SQLAlchemy Async Engine Configuration
# -----------------------------------------------------------------------------
# Production-ready configuration:
# - pool_pre_ping: Checks if connection is alive before using it
# - pool_size/max_overflow: Connection pooling limits to prevent DB overwhelming
# - echo: Logs SQL statements only in debug mode
engine: AsyncEngine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    future=True,
    pool_pre_ping=True,
    pool_size=20,
    max_overflow=10,
)

# -----------------------------------------------------------------------------
# Session Factory
# -----------------------------------------------------------------------------
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)

# Base class for all SQLAlchemy declarative models
Base = declarative_base()

# -----------------------------------------------------------------------------
# Database Session Dependency
# -----------------------------------------------------------------------------
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """
    FastAPI dependency that provides an asynchronous database session.
    Ensures the session is cleanly closed after the request is processed.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
