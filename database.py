from redis_om import get_redis_connection
import os

redis_client = get_redis_connection(
    host='redis-10109.c273.us-east-1-2.ec2.cloud.redislabs.com',
    port=10109,
    decode_responses=True,
    username="default",
    password="LBB4Koh3SYwIAJalgE66huRFSXzikO2a",
)
