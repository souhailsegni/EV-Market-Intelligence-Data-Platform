
import json
from pathlib import Path

import pyarrow as pa

from src.transformations.vehicle_configurations import (
    transform_vehicle_configurations,
)
from src.transformations.vehicle_markets import (
    transform_vehicle_markets,
)
from src.transformations.vehicle_sources import (
    transform_vehicle_sources,
)
from src.transformations.vehicle_specs import (
    transform_vehicle_specs,
)


class PipelineValidationError(ValueError):
    """Raised when the input data cannot be processed by the pipeline."""


def load_raw_vehicles(input_path: str | Path) -> list[dict]:
    """Load raw vehicle records from the OpenEV JSON file."""

    path = Path(input_path)

    if not path.is_file():
        raise FileNotFoundError(f"Input file not found: {path}")

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as exc:
        raise PipelineValidationError(
            f"Invalid JSON file: {path}"
        ) from exc

    if not isinstance(data, dict):
        raise PipelineValidationError(
            "The JSON root must be an object."
        )

    vehicles = data.get("vehicles")

    if not isinstance(vehicles, list):
        raise PipelineValidationError(
            "The JSON file must contain a 'vehicles' list."
        )

    if not vehicles:
        raise PipelineValidationError(
            "The 'vehicles' list is empty."
        )

    return vehicles


def run_transformation_pipeline(
    input_path: str | Path,
) -> dict[str, pa.Table]:
    """
    Run all four dataset transformations.

    Returns:
        Dictionary containing four PyArrow tables.
    """

    vehicles = load_raw_vehicles(input_path)

    tables = {
        "vehicle_configurations": transform_vehicle_configurations(
            vehicles
        ),
        "vehicle_markets": transform_vehicle_markets(
            vehicles
        ),
        "vehicle_sources": transform_vehicle_sources(
            vehicles
        ),
        "vehicle_specs": transform_vehicle_specs(
            vehicles
        ),
    }

    return tables
