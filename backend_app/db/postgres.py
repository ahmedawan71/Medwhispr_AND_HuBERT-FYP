from contextlib import asynccontextmanager
from backend_app.config import Config
from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession 
from sqlalchemy.orm import sessionmaker



# DATABASE_URL: str = Config.DATABASE_URL
# ECHO: bool = Config.ECHO

# async_engine = create_async_engine(
#     url=DATABASE_URL,
#     echo=ECHO #turn off in production from env
# )

# async def get_session() -> AsyncSession: #type:ignore
    
#     Session = sessionmaker(
#         bind=async_engine,
#         class_ = AsyncSession,
#         expire_on_commit=False        
#     ) 

#     async with Session() as session:
#         yield session



# AsyncSessionFactory = sessionmaker(
#     bind=async_engine,
#     class_=AsyncSession,
#     expire_on_commit=False,
# )

# @asynccontextmanager
# async def get_snapshot_session() -> AsyncSession: # type: ignore
    
#     async with AsyncSessionFactory() as session:
#         yield session
