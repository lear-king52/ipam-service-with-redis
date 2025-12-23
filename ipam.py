 # ipam.py
import redis

class RedisIPAM:
    def __init__(self, vni, redis_host='localhost', redis_port=6379):
        self.vni = vni
        self.redis = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)
        self.available_set = f"VNI:{vni}:available"
        self.assigned_hash = f"VNI:{vni}:assigned"

    def initialize_pool(self, ip_list):
        if self.redis.scard(self.available_set) == 0:
            self.redis.sadd(self.available_set, *ip_list)

    def assign_ip(self, host_id):
        ip = self.redis.spop(self.available_set)
        if not ip:
            raise Exception("No IP available")
        self.redis.hset(self.assigned_hash, ip, host_id)
        return ip

    def release_ip(self, ip):
        if self.redis.hexists(self.assigned_hash, ip):
            self.redis.hdel(self.assigned_hash, ip)
            self.redis.sadd(self.available_set, ip)
 