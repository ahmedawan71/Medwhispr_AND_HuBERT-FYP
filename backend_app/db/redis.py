import redis.asyncio as redis
from backend_app.config import Config

############################### JWT TOKEN BLOCKLIST ###############################

# JTI_EXPIRY = 3600


# redis_token_blocklist = redis.Redis(
#     host=Config.REDIS_HOST,
#     port=Config.REDIS_PORT,
#     username=Config.REDIS_USERNAME,
#     password=Config.REDIS_PASSWORD,
#     db=0,
# )


# async def add_jti_to_blocklist(jti: str, expiry: int = JTI_EXPIRY) -> None:
#     await redis_token_blocklist.set(
#         name=jti,
#         value="",
#         ex=expiry
#     )


# async def token_in_blocklist(jti: str) -> bool:
#     jti = await redis_token_blocklist.get(jti)

#     return jti is not None

# ############################# USER STATUS CACHING #############################
# USER_STATUS_EXPIRY = 86400  # 86400 seconds == 24 hours

# # Client for User Status Caching
# redis_user_status = redis.Redis(
#     host=Config.REDIS_HOST,
#     port=Config.REDIS_PORT,
#     username=Config.REDIS_USERNAME,
#     password=Config.REDIS_PASSWORD,
#     db=1,
# )


# async def cache_user_status(
#     user_id: int,
#     is_active: bool,
#     expiry: int = USER_STATUS_EXPIRY
# ) -> None:
#     status = "1" if is_active else "0"
#     await redis_user_status.set(
#         name=user_id,  # No need for prefix since we're using a separate DB
#         value=status,
#         ex=expiry
#     )


# async def get_cached_user_status(user_id: int) -> bool | None:
#     status = await redis_user_status.get(user_id)
#     if status is None:
#         return None
#     return status.decode('utf-8') == "1"
