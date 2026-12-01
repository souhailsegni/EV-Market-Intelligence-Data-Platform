
import json
from pathlib import Path

from src.transformations.vehicle_markets import (
    transform_vehicle_markets,
)


def main():
    source_path = Path("data/raw/openev_vehicles.json")

    with source_path.open(encoding="utf-8") as file:
        data = json.load(file)

    table = transform_vehicle_markets(data["vehicles"])

    print("Transformation successful")
    print("Rows:", table.num_rows)
    print("Columns:", table.num_columns)
    print("Schema:")
    print(table.schema)

    print("\nFirst 10 rows:")
    print(table.slice(0, 10).to_pydict())

    print("\nDistinct country codes:")
    country_codes = set(
        table.column("country_code").to_pylist()
    )
    print(sorted(country_codes))


if __name__ == "__main__":
    main()
