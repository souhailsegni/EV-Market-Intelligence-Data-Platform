
import json
from pathlib import Path

import pytest

from src.transformations.vehicle_markets import (
    VehicleMarketsValidationError,
    transform_vehicle_markets,
)


@pytest.fixture
def vehicles():
    path = Path("data/raw/openev_vehicles.json")

    with path.open(encoding="utf-8") as file:
        data = json.load(file)

    return data["vehicles"]


def test_transforms_all_market_entries(vehicles):
    table = transform_vehicle_markets(vehicles)

    assert table.num_rows == 6579
    assert table.num_columns == 2


def test_composite_key_is_unique(vehicles):
    table = transform_vehicle_markets(vehicles)

    unique_codes = table.column("unique_code").to_pylist()
    country_codes = table.column("country_code").to_pylist()

    keys = list(zip(unique_codes, country_codes))

    assert len(keys) == len(set(keys))


def test_invalid_country_code_is_rejected():
    vehicle = {
        "unique_code": "test:vehicle:2025:base",
        "markets": ["USA"],
    }

    with pytest.raises(VehicleMarketsValidationError):
        transform_vehicle_markets([vehicle])


def test_duplicate_market_code_is_rejected():
    vehicle = {
        "unique_code": "test:vehicle:2025:base",
        "markets": ["DE", "DE"],
    }

    with pytest.raises(VehicleMarketsValidationError):
        transform_vehicle_markets([vehicle])


def test_empty_market_list_is_rejected():
    vehicle = {
        "unique_code": "test:vehicle:2025:base",
        "markets": [],
    }

    with pytest.raises(VehicleMarketsValidationError):
        transform_vehicle_markets([vehicle])
