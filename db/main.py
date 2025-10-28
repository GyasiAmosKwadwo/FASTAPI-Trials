from sqlmodel import create_engine, text
from sqlalchemy.ext.asyncio import  create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession
from config import Config

engine = create_async_engine(
    url = Config.DATABASE_URL,
    echo = True,
    )

async def get_session():
    async with engine.begin() as conn:
        message = text("SELECT 'Hello Database!!';")
        results = await conn.execute(message)
        print (results.all())
        

