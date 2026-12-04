
from pymongo import AsyncMongoClient
from pydantic_settings import BaseSettings, SettingsConfigDict


# Application settings
class Settings(BaseSettings):

    mongodb_uri: str
    database_name: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )


settings = Settings()


# Create MongoDB client
client = AsyncMongoClient(settings.mongodb_uri)


# Select database
db = client[settings.database_name]


# Connect to MongoDB
async def connect_db():
    await client.admin.command("ping")
    print("MongoDB connected successfully!")


# Close MongoDB connection
async def close_db():
    await client.close()
    print("MongoDB connection closed!")
