
import pyarrow as pa

from src.schemas.vehicle_configurations import (
    VEHICLE_CONFIGURATIONS_SCHEMA,
)


class VehicleConfigurationValidationError(ValueError):
    """Raised when a vehicle configuration record is invalid."""


def _required_string(record: dict, field: str, path: str) -> str:
    value = record.get(field)

    if not isinstance(value, str) or not value.strip():
        raise VehicleConfigurationValidationError(
            f"{path} must be a non-empty string"
        )

    return value


def _required_object(record: dict, field: str) -> dict:
    value = record.get(field)

    if not isinstance(value, dict):
        raise VehicleConfigurationValidationError(
            f"{field} must be an object"
        )

    return value


def _optional_string(record: dict, field: str, path: str) -> str | None:
    value = record.get(field)

    if value is None:
        return None

    if not isinstance(value, str) or not value.strip():
        raise VehicleConfigurationValidationError(
            f"{path} must be a non-empty string or null"
        )

    return value


def transform_vehicle_configurations(
    vehicles: list[dict],
) -> pa.Table:
    """
    Transform OpenEV vehicle records into a typed Arrow table.

    Grain: one row per vehicle configuration.
    Primary key: unique_code.
    """

    rows = []
    seen_codes = set()

    for index, vehicle in enumerate(vehicles):
        if not isinstance(vehicle, dict):
            raise VehicleConfigurationValidationError(
                f"Vehicle at index {index} must be an object"
            )

        try:
            unique_code = _required_string(
                vehicle, "unique_code", "unique_code"
            )

            if unique_code in seen_codes:
                raise VehicleConfigurationValidationError(
                    f"Duplicate unique_code: {unique_code}"
                )

            make = _required_object(vehicle, "make")
            model = _required_object(vehicle, "model")
            trim = _required_object(vehicle, "trim")

            year = vehicle.get("year")
            if (
                not isinstance(year, int)
                or isinstance(year, bool)
                or year <= 0
            ):
                raise VehicleConfigurationValidationError(
                    "year must be a positive integer"
                )

            row = {
                "unique_code": unique_code,
                "make_slug": _required_string(
                    make, "slug", "make.slug"
                ),
                "make_name": _required_string(
                    make, "name", "make.name"
                ),
                "model_slug": _required_string(
                    model, "slug", "model.slug"
                ),
                "model_name": _required_string(
                    model, "name", "model.name"
                ),
                "year": year,
                "trim_slug": _required_string(
                    trim, "slug", "trim.slug"
                ),
                "trim_name": _required_string(
                    trim, "name", "trim.name"
                ),
                "variant_slug": None,
                "variant_name": None,
                "variant_kind": None,
                "vehicle_type": _required_string(
                    vehicle, "vehicle_type", "vehicle_type"
                ),
            }

            variant = vehicle.get("variant")

            if variant is not None:
                if not isinstance(variant, dict):
                    raise VehicleConfigurationValidationError(
                        "variant must be an object or null"
                    )

                row["variant_slug"] = _optional_string(
                    variant, "slug", "variant.slug"
                )
                row["variant_name"] = _optional_string(
                    variant, "name", "variant.name"
                )
                row["variant_kind"] = _optional_string(
                    variant, "kind", "variant.kind"
                )

            rows.append(row)
            seen_codes.add(unique_code)

        except VehicleConfigurationValidationError as exc:
            raise VehicleConfigurationValidationError(
                f"Invalid vehicle at index {index}: {exc}"
            ) from exc

    return pa.Table.from_pylist(
        rows,
        schema=VEHICLE_CONFIGURATIONS_SCHEMA,
    )
