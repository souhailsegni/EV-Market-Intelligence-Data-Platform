
import os
from pathlib import Path

import boto3
from botocore.config import Config
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = PROJECT_ROOT / "infrastructure" / "storage" / ".env"

load_dotenv(ENV_FILE)


def create_s3_client():
    """
    Create an S3 client configured for the local RustFS instance.
    """
    access_key = os.getenv("RUSTFS_ACCESS_KEY")
    secret_key = os.getenv("RUSTFS_SECRET_KEY")

    if not access_key or not secret_key:
        raise ValueError(
            "RustFS credentials are missing. "
            f"Check the environment file: {ENV_FILE}"
        )

    endpoint_url = os.getenv(
        "RUSTFS_ENDPOINT_URL",
        "http://localhost:9000",
    )

    return boto3.client(
        "s3",
        endpoint_url=endpoint_url,
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        region_name="us-east-1",
        config=Config(
            signature_version="s3v4",
            s3={"addressing_style": "path"},
        ),
    )


def check_connection() -> bool:
    """
    Verify connectivity by listing available buckets.
    """
    client = create_s3_client()
    response = client.list_buckets()

    buckets = [
        bucket["Name"]
        for bucket in response.get("Buckets", [])
    ]

    print("Successfully connected to RustFS.")
    print(f"Available buckets: {buckets}")

    return True


def upload_file(
    file_path: str | Path,
    bucket_name: str,
    object_key: str,
) -> dict:
    """
    Upload a local file to an S3-compatible bucket.
    """
    client = create_s3_client()
    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")

    client.upload_file(
        str(file_path),
        bucket_name,
        object_key,
        ExtraArgs={
            "ContentType": "application/json",
        },
    )

    return client.head_object(
        Bucket=bucket_name,
        Key=object_key,
    )

