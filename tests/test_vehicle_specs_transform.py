
import pytest

from src.transformations.vehicle_specs import (
    VehicleSpecsValidationError,
    transform_vehicle_specs,
)

def assert_nested_values_preserved(source, transformed):
    if isinstance(source, dict):
        assert isinstance(transformed, dict)

        for key, value in source.items():
            assert key in transformed
            assert_nested_values_preserved(value, transformed[key])

    elif isinstance(source, list):
        assert isinstance(transformed, list)
        assert len(source) == len(transformed)

        for source_item, transformed_item in zip(source, transformed):
            assert_nested_values_preserved(source_item, transformed_item)

    else:
        assert transformed == source


@pytest.fixture(scope="module")
def raw_vehicles():
    from pathlib import Path
    import json

    data_path = Path("data/raw/openev_vehicles.json")

    with data_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return data["vehicles"]


@pytest.fixture(scope="module")
def specs_table(raw_vehicles):
    return transform_vehicle_specs(raw_vehicles)


def test_transforms_all_vehicle_records(specs_table, raw_vehicles):
    assert specs_table.num_rows == len(raw_vehicles)
    assert specs_table.num_columns == 17


def test_unique_codes_are_unique(specs_table):
    unique_codes = specs_table.column("unique_code").to_pylist()

    assert len(unique_codes) == len(set(unique_codes))


def test_nested_structures_are_preserved(raw_vehicles, specs_table):
    source_vehicle = raw_vehicles[0]
    transformed_vehicle = specs_table.to_pylist()[0]

    assert transformed_vehicle["unique_code"] == source_vehicle["unique_code"]

    spec_fields = [
        "battery",
        "powertrain",
        "charging",
        "charge_ports",
        "range",
    ]

    for field in spec_fields:
        assert_nested_values_preserved(
            source_vehicle[field],
            transformed_vehicle[field],
        )


def test_optional_fields_preserve_null_values():
    vehicle = {
        "unique_code": "test-vehicle-001",
        "battery": {},
        "powertrain": {},
        "charging": {},
        "charge_ports": [{"connector": "CCS"}],
        "range": {},
    }

    table = transform_vehicle_specs([vehicle])
    row = table.to_pylist()[0]

    assert row["performance"] is None
    assert row["dimensions"] is None
    assert row["pricing"] is None


def test_duplicate_unique_code_is_rejected():
    vehicle = {
        "unique_code": "duplicate-001",
        "battery": {},
        "powertrain": {},
        "charging": {},
        "charge_ports": [{"connector": "CCS"}],
        "range": {},
    }

    with pytest.raises(VehicleSpecsValidationError, match="Duplicate"):
        transform_vehicle_specs([vehicle, vehicle])


def test_missing_required_structure_is_rejected():
    vehicle = {
        "unique_code": "test-vehicle-002",
        "powertrain": {},
        "charging": {},
        "charge_ports": [{"connector": "CCS"}],
        "range": {},
    }

    with pytest.raises(VehicleSpecsValidationError, match="battery"):
        transform_vehicle_specs([vehicle])


def test_invalid_optional_structure_is_rejected():
    vehicle = {
        "unique_code": "test-vehicle-003",
        "battery": {},
        "powertrain": {},
        "charging": {},
        "charge_ports": [{"connector": "CCS"}],
        "range": {},
        "performance": "invalid",
    }

    with pytest.raises(VehicleSpecsValidationError, match="performance"):
        transform_vehicle_specs([vehicle])


def test_invalid_nested_type_is_rejected():
    vehicle = {
        "unique_code": "test-vehicle-004",
        "battery": {"heat_pump": "yes"},
        "powertrain": {},
        "charging": {},
        "charge_ports": [{"connector": "CCS"}],
        "range": {},
    }

    with pytest.raises(VehicleSpecsValidationError):
        transform_vehicle_specs([vehicle])


def test_empty_charge_ports_are_rejected():
    vehicle = {
        "unique_code": "test-vehicle-005",
        "battery": {},
        "powertrain": {},
        "charging": {},
        "charge_ports": [],
        "range": {},
    }

    with pytest.raises(VehicleSpecsValidationError, match="charge_ports"):
        transform_vehicle_specs([vehicle])
