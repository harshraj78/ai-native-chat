from typing import Annotated

from fastapi import Depends, Header, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.repositories.users import UserRepository
from app.db.session import get_session
from app.services.auth_context import CurrentUser


async def get_current_user(
    session: Annotated[AsyncSession, Depends(get_session)],
    clerk_user_id: Annotated[str | None, Header(alias="x-clerk-user-id")] = None,
    email: Annotated[str | None, Header(alias="x-user-email")] = None,
) -> CurrentUser:
    if not clerk_user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authenticated user context",
        )

    user = await UserRepository(session).upsert_from_auth(
        clerk_id=clerk_user_id,
        email=email or f"{clerk_user_id}@users.local",
    )
    await session.commit()

    return CurrentUser(
        id=user.id,
        clerk_id=user.clerk_id,
        email=user.email,
        is_pro=user.is_pro,
    )
