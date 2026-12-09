from langgraph.checkpoint.memory import InMemorySaver
from pymongo import AsyncMongoClient
from app.core.config import settings
def create_checkpointer() -> InMemorySaver:
    return InMemorySaver()


client = AsyncMongoClient(settings.mongo_uri)

db = client[settings.mongo_db_name]


async def connect_database():

    await client.admin.command("ping")

    await db.users.create_index(
        "email",
        unique=True
    )

    await db.document_threads.create_index(
        "thread_id",
        unique=True
    )

    await db.workflows.create_index(
        [
            ("user_id", 1),
            ("created_at", -1)
        ]
    )

    print("MongoDB connected successfully!")


async def close_database():

    await client.close()

    print("MongoDB connection closed!")
