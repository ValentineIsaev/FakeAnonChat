from aiogram.fsm.storage.redis import RedisStorage

import redis.asyncio as redis

fsm_redis = redis.Redis(host='localhost',
                        db=0)
redis_storage = RedisStorage(redis=fsm_redis)
