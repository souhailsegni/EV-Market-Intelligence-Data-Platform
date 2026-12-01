
import json
from datetime import timezone
from pathlib import Path

import pytest

from src.transformations.vehicle_sources import (
    VehicleSourcesValidationError,
    transform_vehicle_sources,
)


@pytest.fixture
def vehicles():
    path = Path("data/raw/openev_vehicles.json")

    with path.open(encoding="utf-8") as file:
        return json.load(file)["vehicles"]


def test_transforms_all_source_entries(vehicles):
    table = transform_vehicle_sources(vehicles)

    assert table.num_rows == 1406
    assert table.num_columns == 6


def test_accessed_at_is_utc_timestamp(vehicles):
    table = transform_vehicle_sources(vehicles)

    timestamp = table.column("accessed_at")[0].as_py()

    assert timestamp.tzinfo is not None
    assert timestamp.utcoffset().total_seconds() == 0


def test_publisher_is_nullable():
    vehicle = {
        "unique_code": "test:vehicle:2025:base",
        "sources": [
            {
                "type": "oem",
                "title": "Test specifications",
                "url": "https://example.com",
                "accessed_at": "2025-01-15T00:00:00Z",
            }
        ],
    }

    table = transform_vehicle_sources([vehicle])

    assert table.column("publisher").to_pylist() == [None]


def test_invalid_timestamp_is_rejected():
    vehicle = {
        "unique_code": "test:vehicle:2025:base",
        "sources": [
            {
                "type": "oem",
                "title": "Test specifications",
                "url": "https://example.com",
                "accessed_at": "not-a-date",
            }
        ],
    }

    with pytest.raises(VehicleSourcesValidationError):
        transform_vehicle_sources([vehicle])


def test_missing_source_url_is_rejected():
    vehicle = {
        "unique_code": "test:vehicle:2025:base",
        "sources": [
            {
                "type": "oem",
                "title": "Test specifications",
                "accessed_at": "2025-01-15T00:00:00Z",
            }
        ],
    }

    with pytest.raises(VehicleSourcesValidationError):
        transform_vehicle_sources([vehicle])
