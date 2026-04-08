# app/storage/blob.py
from azure.storage.blob import BlobServiceClient
from app.config import settings

_service = BlobServiceClient.from_connection_string(settings.blob_connection_string)
_container_client = _service.get_container_client(settings.blob_container)


def upload_to_blob(file_name: str, data: bytes) -> str:
    """Upload binary data to Azure Blob Storage and return the blob URL."""
    blob_client = _container_client.get_blob_client(file_name)
    blob_client.upload_blob(data, overwrite=True)
    return blob_client.url
