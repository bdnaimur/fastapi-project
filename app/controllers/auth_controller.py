
from fastapi import HTTPException, status
from pwdlib import PasswordHash

from app.database.connection import db


password_hash = PasswordHash.recommended()


async def signin_controller(data):

    # 1. Find user by email
    user = await db.users.find_one({
        "email": data.email
    })

    # 2. Check whether user exists
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # 3. Verify password
    is_password_valid = password_hash.verify(
        data.password,
        user["password"]
    )

    if not is_password_valid:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # 4. Return success
    return {
        "message": "Sign-in successful",
        "user": {
            "id": str(user["_id"]),
            "name": user["name"],
            "email": user["email"]
        }
    }
