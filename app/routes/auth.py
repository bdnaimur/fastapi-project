
from fastapi import APIRouter

from app.schemas.auth_schema import SignInSchema
from app.controllers.auth_controller import signin_controller


router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


@router.post("/signin")
async def signin(data: SignInSchema):

    return await signin_controller(data)
