

from fastapi import APIRouter, HTTPException
from services.externalapi_service import get_external_user

router = APIRouter()


@router.get("/external-user")
async def external_user():

    user = await get_external_user()

    if user is None:
        raise HTTPException(
            status_code=502,
            detail="External API communication failed"
        )

    return user
