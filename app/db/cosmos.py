# app/db/cosmos.py
from azure.cosmos import CosmosClient
from app.config import settings

client = CosmosClient(settings.cosmos_endpoint, credential=settings.cosmos_key)
database = client.get_database_client(settings.cosmos_database)
container = database.get_container_client(settings.cosmos_container)
