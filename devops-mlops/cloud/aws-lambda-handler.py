import json
import boto3
import os
from urllib.parse import unquote_plus

s3 = boto3.client("s3")
dynamodb = boto3.resource("dynamodb")
table_name = os.environ.get("TABLE_NAME", "file-metadata")
table = dynamodb.Table(table_name)


def lambda_handler(event: dict, context) -> dict:
    print(f"Received event: {json.dumps(event, indent=2)}")

    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        key = unquote_plus(record["s3"]["object"]["key"])
        size = record["s3"]["object"]["size"]
        etag = record["s3"]["object"]["eTag"]

        try:
            resp = s3.head_object(Bucket=bucket, Key=key)
            content_type = resp.get("ContentType", "application/octet-stream")

            metadata = {
                "s3_key": key,
                "bucket": bucket,
                "size_bytes": size,
                "etag": etag,
                "content_type": content_type,
                "processed": True,
            }

            table.put_item(Item=metadata)
            print(f"Stored metadata for {key}")

        except Exception as e:
            print(f"Error processing {key}: {str(e)}")
            return {
                "statusCode": 500,
                "body": json.dumps({"error": str(e)}),
            }

    return {
        "statusCode": 200,
        "body": json.dumps({"processed": len(event.get("Records", []))}),
    }


def get_file_metadata(s3_key: str) -> dict | None:
    resp = table.get_item(Key={"s3_key": s3_key})
    return resp.get("Item")


def list_recent_files(limit: int = 10) -> list[dict]:
    resp = table.scan(Limit=limit)
    return resp.get("Items", [])
