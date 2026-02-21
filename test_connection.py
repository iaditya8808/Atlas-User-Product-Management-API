from pymongo import MongoClient

MONGO_URL = "mongodb+srv://testuser:test123@almlcluster.2sg5cqw.mongodb.net/?appName=ALMLCluster"

client = MongoClient(MONGO_URL)

print("Trying to connect...")

print(client.list_database_names())

print("Connected successfully!")