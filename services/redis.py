from redis import Redis

redis = Redis(host="localhost", port=6382, decode_responses=True)