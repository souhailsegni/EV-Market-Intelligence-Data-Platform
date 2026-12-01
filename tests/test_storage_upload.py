
import hashlib
from pathlib import Path

from src.storage.client import create_s3_client, upload_file


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_upload_raw_openev_json():
    source_file = PROJECT_ROOT / "data" / "raw" / "openev_vehicles.json"

    object_key = (
        "openev/vehicles/"
        "ingestion_date=2026-12-01/"
        "openev_vehicles.json"
    )

    metadata = upload_file(
        file_path=source_file,
        bucket_name="ev-bronze",
        object_key=object_key,
    )

    client = create_s3_client()

    response = client.get_object(
        Bucket="ev-bronze",
        Key=object_key,
    )

    uploaded_content = response["Body"].read()
    original_content = source_file.read_bytes()

    original_hash = hashlib.sha256(original_content).hexdigest()
    uploaded_hash = hashlib.sha256(uploaded_content).hexdigest()

    assert metadata["ContentLength"] == source_file.stat().st_size
    assert original_hash == uploaded_hash
