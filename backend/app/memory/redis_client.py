import redis, json
from datetime import datetime
import os

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

class RedisMemory:
    def __init__(self, url=REDIS_URL):
        self.r = redis.from_url(url, decode_responses=True)
        self.limit = int(os.getenv("MEMORY_LIMIT", 6))

    def _key(self, session_id):
        return f"session:{session_id}:context"

    def append_message(self, session_id, role, text):
        key = self._key(session_id)
        item = json.dumps({"role": role, "content": text, "ts": datetime.utcnow().isoformat()})
        self.r.rpush(key, item)
        self.r.ltrim(key, -self.limit, -1)

    def get_context(self, session_id):
        key = self._key(session_id)
        items = self.r.lrange(key, 0, -1)
        return [json.loads(x) for x in items]
