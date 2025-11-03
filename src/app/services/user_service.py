from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import select

from app.models.user import User

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession

    from app.schemas.user import UserCreate


async def create_user(db: AsyncSession, user: UserCreate):
    new_user = User(email=user.email, name=user.name)
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user


async def get_user_by_email(db: AsyncSession, email: str):
    result = await db.execute(select(User).filter_by(email=email))
    return result.scalar_one_or_none()
