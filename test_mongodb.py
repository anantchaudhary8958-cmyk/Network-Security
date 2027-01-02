
from pymongo import MongoClient
from urllib.parse import quote_plus

username = quote_plus("your_username")
password = quote_plus("your_password")

uri = (
    f"mongodb://{username}:{password}@"
    "ac-pv9kfhw-shard-00-00.28qh6zm.mongodb.net:27017,"
    "ac-pv9kfhw-shard-00-01.28qh6zm.mongodb.net:27017,"
    "ac-pv9kfhw-shard-00-02.28qh6zm.mongodb.net:27017/"
    "?ssl=true&replicaSet=atlas-a7mu7r-shard-0&authSource=admin"
)

client = MongoClient(uri)

try:
    client.admin.command("ping")
    print("Connected successfully!")

except Exception as e:
    print("MongoDB connection failed:", e)

finally:
    client.close()
