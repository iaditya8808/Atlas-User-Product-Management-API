from pymongo import MongoClient

MONGO_URL = "mongodb+srv://testuser:test123@almlcluster.2sg5cqw.mongodb.net/?appName=ALMLCluster"

client = MongoClient(MONGO_URL)

db = client["atlas_user_product_db"]

users_collection = db["users"]
products_collection = db["products"]