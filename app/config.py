import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    blob_connection_string = os.getenv("AZURE_BLOB_CONNECTION_STRING")
    blob_container = os.getenv("AZURE_BLOB_CONTAINER")

    cosmos_endpoint = os.getenv("COSMOS_ENDPOINT")
    cosmos_key = os.getenv("COSMOS_KEY")
    cosmos_database = os.getenv("COSMOS_DATABASE")
    cosmos_container = os.getenv("COSMOS_CONTAINER")

    openai_api_key = os.getenv("AZURE_OPENAI_API_KEY")
    openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    openai_api_version = os.getenv("AZURE_OPENAI_API_VERSION")
    chat_deployment = os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT")
    embed_deployment = os.getenv("AZURE_OPENAI_EMBED_DEPLOYMENT")

settings = Settings()