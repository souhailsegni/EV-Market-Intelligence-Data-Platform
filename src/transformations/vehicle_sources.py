
from datetime import datetime, timezone

import pyarrow as pa

from src.schemas.vehicle_sources import VEHICLE_SOURCES_SCHEMA


class VehicleSourcesValidationError(ValueError):
    """Raised when vehicle source data is invalid."""


def _required_string(record: dict, field: str, path: str) -> str:
    value = record.get(field)

    if not isinstance(value, str) or not value.strip():
        raise VehicleSourcesValidationError(
            f"{path} must be a non-empty string"
        )

    return value


def _optional_string(record: dict, field: str, path: str) -> str | None:
    value = record.get(field)

    if value is None:
        return None

    if not isinstance(value, str) or not value.strip():
        raise VehicleSourcesValidationError(
            f"{path} must be a non-empty string or null"
        )

    return value


def _parse_utc_timestamp(value: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))

        if parsed.tzinfo is None:
            raise ValueError("Timezone information is missing")

        return parsed.astimezone(timezone.utc)

    except (ValueError, TypeError) as exc:
        raise VehicleSourcesValidationError(
            f"Invalid accessed_at timestamp: {value!r}"
        ) from exc


def transform_vehicle_sources(vehicles: list[dict]) -> pa.Table:
    """
    Transform nested OpenEV sources into a normalized Arrow table.

    Grain: one row per vehicle configuration and source entry.
    """

    rows = []

    for index, vehicle in enumerate(vehicles):
        if not isinstance(vehicle, dict):
            raise VehicleSourcesValidationError(
                f"Vehicle at index {index} must be an object"
            )

        unique_code = _required_string(
            vehicle, "unique_code", "unique_code"
        )

        sources = vehicle.get("sources")

        if not isinstance(sources, list) or not sources:
            raise VehicleSourcesValidationError(
                f"Vehicle {unique_code}: sources must be a non-empty list"
            )

        for source_index, source in enumerate(sources):
            if not isinstance(source, dict):
                raise VehicleSourcesValidationError(
                    f"Vehicle {unique_code}, source {source_index}: "
                    "source must be an object"
                )

            try:
                rows.append(
                    {
                        "unique_code": unique_code,
                        "source_type": _required_string(
                            source, "type", "source.type"
                        ),
                        "title": _required_string(
                            source, "title", "source.title"
                        ),
                        "url": _required_string(
                            source, "url", "source.url"
                        ),
                        "accessed_at": _parse_utc_timestamp(
                            _required_string(
                                source, "accessed_at", "source.accessed_at"
                            )
                        ),
                        "publisher": _optional_string(
                            source, "publisher", "source.publisher"
                        ),
                    }
                )

            except VehicleSourcesValidationError as exc:
                raise VehicleSourcesValidationError(
                    f"Vehicle {unique_code}, source {source_index}: {exc}"
                ) from exc

    return pa.Table.from_pylist(
        rows,
        schema=VEHICLE_SOURCES_SCHEMA,
    )
