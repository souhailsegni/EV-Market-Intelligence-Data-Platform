
import pyarrow as pa

from src.schemas.vehicle_specs import VEHICLE_SPECS_SCHEMA


class VehicleSpecsValidationError(ValueError):
    """Raised when vehicle specifications fail validation."""


REQUIRED_STRUCT_FIELDS = (
    "battery",
    "powertrain",
    "charging",
    "range",
)

OPTIONAL_STRUCT_FIELDS = (
    "performance",
    "dimensions",
    "weights",
    "body",
    "capacity",
    "pricing",
    "availability",
    "software",
    "v2x",
    "wheels_tires",
    "links",
)


def _validate_required_struct(
    vehicle: dict,
    field_name: str,
    unique_code: str,
) -> None:
    value = vehicle.get(field_name)

    if not isinstance(value, dict):
        raise VehicleSpecsValidationError(
            f"Vehicle '{unique_code}': "
            f"'{field_name}' must be a dictionary."
        )


def _validate_optional_struct(
    vehicle: dict,
    field_name: str,
    unique_code: str,
) -> None:
    value = vehicle.get(field_name)

    if value is not None and not isinstance(value, dict):
        raise VehicleSpecsValidationError(
            f"Vehicle '{unique_code}': "
            f"'{field_name}' must be a dictionary or None."
        )


def transform_vehicle_specs(
    vehicles: list[dict],
) -> pa.Table:
    """
    Transform raw OpenEV vehicle records into a PyArrow table.

    Record grain:
        One row per vehicle configuration (unique_code).

    Nested structures and lists are preserved.
    PyArrow enforces the declared schema and data types.
    """

    if not isinstance(vehicles, list):
        raise VehicleSpecsValidationError(
            "'vehicles' must be a list."
        )

    rows = []
    seen_unique_codes = set()

    spec_fields = [
        field.name
        for field in VEHICLE_SPECS_SCHEMA
        if field.name != "unique_code"
    ]

    for index, vehicle in enumerate(vehicles):

        if not isinstance(vehicle, dict):
            raise VehicleSpecsValidationError(
                f"Vehicle at index {index} must be a dictionary."
            )

        unique_code = vehicle.get("unique_code")

        if not isinstance(unique_code, str) or not unique_code.strip():
            raise VehicleSpecsValidationError(
                f"Vehicle at index {index} has an invalid unique_code."
            )

        if unique_code in seen_unique_codes:
            raise VehicleSpecsValidationError(
                f"Duplicate unique_code found: '{unique_code}'."
            )

        seen_unique_codes.add(unique_code)

        # Validate required nested structures.
        for field_name in REQUIRED_STRUCT_FIELDS:
            _validate_required_struct(
                vehicle,
                field_name,
                unique_code,
            )

        # Validate optional nested structures.
        for field_name in OPTIONAL_STRUCT_FIELDS:
            _validate_optional_struct(
                vehicle,
                field_name,
                unique_code,
            )

        # Validate required charge ports.
        charge_ports = vehicle.get("charge_ports")

        if not isinstance(charge_ports, list) or not charge_ports:
            raise VehicleSpecsValidationError(
                f"Vehicle '{unique_code}': "
                "'charge_ports' must be a non-empty list."
            )

        # Preserve the original nested structures.
        row = {
            "unique_code": unique_code,
        }

        for field_name in spec_fields:
            row[field_name] = vehicle.get(field_name)

        rows.append(row)

    try:
        return pa.Table.from_pylist(
            rows,
            schema=VEHICLE_SPECS_SCHEMA,
        )

    except (pa.ArrowInvalid, pa.ArrowTypeError) as exc:
        raise VehicleSpecsValidationError(
            f"Could not build vehicle specs Arrow table: {exc}"
        ) from exc
