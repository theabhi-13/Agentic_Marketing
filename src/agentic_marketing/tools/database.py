import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv

# Ensure environment variables are loaded
load_dotenv()

class MongoDBClient:
    _client = None

    @classmethod
    def get_client(cls):
        """Singleton pattern to ensure only one connection pool exists."""
        if cls._client is None:
            uri = os.getenv("MONGO_URI")
            if not uri:
                raise ValueError("MONGO_URI not found in environment variables.")
            
            try:
                # PyMongo handles pooling internally (default maxPoolSize=100)
                cls._client = MongoClient(uri, serverSelectionTimeoutMS=5000)
                # Force a connection to verify the server is available
                cls._client.admin.command('ping')
                print("Successfully connected to MongoDB.")
            except ConnectionFailure:
                print("MongoDB connection failed.")
                raise
        return cls._client

def get_db_collection(collection_name="leads"):
    """Helper function to get a specific collection."""
    client = MongoDBClient.get_client()
    db_name = os.getenv("MONGO_DB_NAME", "forge_5_db")
    return client[db_name][collection_name]