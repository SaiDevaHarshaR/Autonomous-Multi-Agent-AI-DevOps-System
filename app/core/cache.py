import redis
import json

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

def get_cache(key: str):
    data = r.get(key)
    return json.loads(data) if data else None

def set_cache(key: str, value: dict):
    r.set(key, json.dumps(value), ex=3600)  # TTL = 1 hour