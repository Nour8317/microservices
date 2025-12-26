from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from redis_om import redis, get_redis_connection
# import redis
from models import Product, Order
from database import redis_client
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/products")
async def get_products():
    return [Product.get(pk) for pk in Product.all_pks()]


@app.post("/products")
async def create_product(product: Product):
    return product.save()