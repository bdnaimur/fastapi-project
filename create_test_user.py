
import asyncio

from pwdlib import PasswordHash
from app.database.connection import db, connect_db, close_db


password_hash = PasswordHash.recommended()


async def create_user():

    await connect_db()

    # User information
    plain_password = "mypassword123"

    # Generate Argon2 hash
    hashed_password = password_hash.hash(plain_password)

    user = {
        "name": "Test User",
        "email": "abc@gmail.com",
        "password": hashed_password
    }

    # Check if user already exists
    existing_user = await db.users.find_one({
        "email": user["email"]
    })

    if existing_user:
        print("User already exists!")
    else:
        result = await db.users.insert_one(user)
        print("User created successfully!")
        print("User ID:", result.inserted_id)

    await close_db()


asyncio.run(create_user())
