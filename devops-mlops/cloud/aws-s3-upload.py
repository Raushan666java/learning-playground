import boto3
import os
from pathlib import Path
from botocore.exceptions import ClientError


class S3Manager:
    def __init__(self, bucket_name: str, region: str = "us-east-1"):
        self.bucket = bucket_name
        self.s3 = boto3.client("s3", region_name=region)

    def ensure_bucket(self):
        try:
            self.s3.head_bucket(Bucket=self.bucket)
        except ClientError:
            self.s3.create_bucket(Bucket=self.bucket)
            print(f"Created bucket: {self.bucket}")

    def upload_file(self, local_path: str, s3_key: str | None = None) -> str:
        path = Path(local_path)
        if not path.exists():
            raise FileNotFoundError(f"{local_path} not found")
        key = s3_key or path.name
        self.s3.upload_file(str(path), self.bucket, key)
        print(f"Uploaded {local_path} → s3://{self.bucket}/{key}")
        return key

    def download_file(self, s3_key: str, local_path: str):
        self.s3.download_file(self.bucket, s3_key, local_path)
        print(f"Downloaded s3://{self.bucket}/{s3_key} → {local_path}")

    def list_files(self, prefix: str = "") -> list[str]:
        resp = self.s3.list_objects_v2(Bucket=self.bucket, Prefix=prefix)
        return [obj["Key"] for obj in resp.get("Contents", [])]

    def generate_presigned_url(self, s3_key: str, expires: int = 3600) -> str:
        return self.s3.generate_presigned_url(
            "get_object",
            Params={"Bucket": self.bucket, "Key": s3_key},
            ExpiresIn=expires,
        )

    def delete_file(self, s3_key: str):
        self.s3.delete_object(Bucket=self.bucket, Key=s3_key)
        print(f"Deleted s3://{self.bucket}/{s3_key}")


if __name__ == "__main__":
    s3 = S3Manager("my-ml-bucket")
    s3.ensure_bucket()
    s3.upload_file("model.pkl", "models/model.pkl")
    s3.download_file("models/model.pkl", "downloads/model.pkl")
    print("Files:", s3.list_files("models/"))
    print("Presigned URL:", s3.generate_presigned_url("models/model.pkl"))
