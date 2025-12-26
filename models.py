from redis_om import HashModel
# import redis
from database import redis_client


class Product(HashModel):
    name: str
    price: float
    quantity: int
    class Meta:
        database = redis_client

class Order(HashModel):
    product_id: str
    quantity: int
    total_price: float
    class Meta:
        database = redis_client