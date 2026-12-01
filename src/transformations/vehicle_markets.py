
import re

import pyarrow as pa

from src.schemas.vehicle_markets import VEHICLE_MARKETS_SCHEMA


class VehicleMarketsValidationError(ValueError):
    """Raised when vehicle market data is invalid."""


def transform_vehicle_markets(vehicles: list[dict]) -> pa.Table:
    """
    Transform OpenEV markets into a normalized Arrow table.

    Grain: one row per unique_code and country_code.
    Composite key: (unique_code, country_code).
    """

    rows = []
    seen_keys = set()

    for index, vehicle in enumerate(vehicles):
        if not isinstance(vehicle, dict):
            raise VehicleMarketsValidationError(
                f"Vehicle at index {index} must be an object"
            )

        unique_code = vehicle.get("unique_code")

        if not isinstance(unique_code, str) or not unique_code.strip():
            raise VehicleMarketsValidationError(
                f"Vehicle at index {index} has an invalid unique_code"
            )

        markets = vehicle.get("markets")

        if not isinstance(markets, list) or not markets:
            raise VehicleMarketsValidationError(
                f"Vehicle {unique_code}: markets must be a non-empty list"
            )

        local_codes = set()

        for country_code in markets:
            if (
                not isinstance(country_code, str)
                or not re.fullmatch(r"[A-Z]{2}", country_code)
            ):
                raise VehicleMarketsValidationError(
                    f"Vehicle {unique_code}: invalid country code "
                    f"{country_code!r}"
                )

            if country_code in local_codes:
                raise VehicleMarketsValidationError(
                    f"Vehicle {unique_code}: duplicate market "
                    f"{country_code}"
                )

            local_codes.add(country_code)

            key = (unique_code, country_code)

            if key in seen_keys:
                raise VehicleMarketsValidationError(
                    f"Duplicate vehicle-market key: {key}"
                )

            rows.append(
                {
                    "unique_code": unique_code,
                    "country_code": country_code,
                }
            )

            seen_keys.add(key)

    return pa.Table.from_pylist(
        rows,
        schema=VEHICLE_MARKETS_SCHEMA,
    )
