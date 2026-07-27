import os
from pathlib import Path
from azure.storage.blob import BlobServiceClient, ContainerClient
from dotenv import load_dotenv

load_dotenv()


class AzureBlobManager:
    def __init__(self, connection_str: str | None = None):
        conn = connection_str or os.getenv("AZURE_STORAGE_CONNECTION_STRING")
        if not conn:
            raise ValueError("AZURE_STORAGE_CONNECTION_STRING required")
        self.client = BlobServiceClient.from_connection_string(conn)

    def ensure_container(self, name: str) -> ContainerClient:
        container = self.client.get_container_client(name)
        try:
            container.get_container_properties()
        except Exception:
            container.create_container()
            print(f"Created container: {name}")
        return container

    def upload_file(self, container_name: str, local_path: str, blob_name: str | None = None):
        path = Path(local_path)
        if not path.exists():
            raise FileNotFoundError(f"{local_path} not found")
        blob = blob_name or path.name
        container = self.ensure_container(container_name)
        with open(path, "rb") as data:
            container.upload_blob(name=blob, data=data, overwrite=True)
        print(f"Uploaded {local_path} → azure://{container_name}/{blob}")

    def download_file(self, container_name: str, blob_name: str, local_path: str):
        container = self.ensure_container(container_name)
        with open(local_path, "wb") as f:
            data = container.download_blob(blob_name)
            data.readinto(f)
        print(f"Downloaded azure://{container_name}/{blob_name} → {local_path}")

    def list_blobs(self, container_name: str, prefix: str = "") -> list[str]:
        container = self.ensure_container(container_name)
        return [b.name for b in container.list_blobs(name_starts_with=prefix)]

    def generate_sas_url(self, container_name: str, blob_name: str, expiry_hours: int = 1) -> str:
        from datetime import datetime, timedelta, timezone
        from azure.storage.blob import generate_blob_sas, BlobSasPermissions

        container = self.ensure_container(container_name)
        blob = container.get_blob_client(blob_name)

        sas_token = generate_blob_sas(
            account_name=self.client.account_name,
            container_name=container_name,
            blob_name=blob_name,
            account_key=blob.credential.account_key,
            permission=BlobSasPermissions(read=True),
            expiry=datetime.now(timezone.utc) + timedelta(hours=expiry_hours),
        )
        return f"{blob.url}?{sas_token}"

    def delete_blob(self, container_name: str, blob_name: str):
        container = self.ensure_container(container_name)
        container.delete_blob(blob_name)
        print(f"Deleted azure://{container_name}/{blob_name}")


if __name__ == "__main__":
    az = AzureBlobManager()
    az.ensure_container("ml-models")
    az.upload_file("ml-models", "model.pkl", "models/model.pkl")
    print("Blobs:", az.list_blobs("ml-models", "models/"))
    print("SAS URL:", az.generate_sas_url("ml-models", "models/model.pkl"))
