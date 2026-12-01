
import json
from pathlib import Path

from src.transformations.vehicle_configurations import (
    transform_vehicle_configurations,
)


def main():
    source_path = Path("data/raw/openev_vehicles.json")

    with source_path.open(encoding="utf-8") as file:
        data = json.load(file)

    vehicles = data["vehicles"]

    table = transform_vehicle_configurations(vehicles)

    print("Transformation successful")
    print("Rows:", table.num_rows)
    print("Columns:", table.num_columns)
    print("Schema:")
    print(table.schema)

    print("\nFirst 3 records:")
    print(table.slice(0, 3).to_pydict())


if __name__ == "__main__":
    main()
