
import json
from pathlib import Path

import pytest

from src.transformations.vehicle_configurations import (
    VehicleConfigurationValidationError,
    transform_vehicle_configurations,
)


@pytest.fixture
def vehicles():
    path = Path("data/raw/openev_vehicles.json")

    with path.open(encoding="utf-8") as file:
        data = json.load(file)

    return data["vehicles"]


def test_transforms_all_vehicle_records(vehicles):
    table = transform_vehicle_configurations(vehicles)

    assert table.num_rows == len(vehicles)
    assert table.num_columns == 12


def test_unique_code_is_unique(vehicles):
    table = transform_vehicle_configurations(vehicles)

    unique_codes = table.column("unique_code").to_pylist()

    assert len(unique_codes) == len(set(unique_codes))


def test_variant_is_nullable():
    vehicle = {
        "unique_code": "test:vehicle:2025:base",
        "make": {"name": "Test", "slug": "test"},
        "model": {"name": "Vehicle", "slug": "vehicle"},
        "year": 2025,
        "trim": {"name": "Base", "slug": "base"},
        "vehicle_type": "passenger_car",
    }

    table = transform_vehicle_configurations([vehicle])

    assert table.column("variant_name").to_pylist() == [None]


def test_duplicate_unique_code_is_rejected():
    vehicle = {
        "unique_code": "test:vehicle:2025:base",
        "make": {"name": "Test", "slug": "test"},
        "model": {"name": "Vehicle", "slug": "vehicle"},
        "year": 2025,
        "trim": {"name": "Base", "slug": "base"},
        "vehicle_type": "passenger_car",
    }

    with pytest.raises(VehicleConfigurationValidationError):
        transform_vehicle_configurations([vehicle, vehicle])


def test_missing_required_field_is_rejected():
    vehicle = {
        "unique_code": "test:vehicle:2025:base",
        "make": {"name": "Test", "slug": "test"},
        "model": {"name": "Vehicle", "slug": "vehicle"},
        "year": 2025,
        "trim": {"name": "Base", "slug": "base"},
        # vehicle_type intentionally missing
    }

    with pytest.raises(VehicleConfigurationValidationError):
        transform_vehicle_configurations([vehicle])
