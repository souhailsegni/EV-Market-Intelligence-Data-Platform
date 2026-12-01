import json
from collections import Counter
from pathlib import Path


DATA_PATH = Path("data/raw/openev_vehicles.json")


def flatten_keys(data, prefix=""):
    keys = Counter()

    if isinstance(data, dict):
        for key, value in data.items():
            full_key = f"{prefix}.{key}" if prefix else key
            keys[full_key] += 1
            keys.update(flatten_keys(value, full_key))

    elif isinstance(data, list):
        for item in data:
            keys.update(flatten_keys(item, prefix))

    return keys


def main():
    with DATA_PATH.open(encoding="utf-8") as file:
        dataset = json.load(file)

    vehicles = dataset["vehicles"]

    print("\n=== DATASET OVERVIEW ===")
    print("Schema version:", dataset.get("schema_version"))
    print("Generated at:", dataset.get("generated_at"))
    print("Declared vehicle count:", dataset.get("vehicle_count"))
    print("Actual vehicle count:", len(vehicles))

    print("\n=== MARKET COVERAGE ===")

    makes = Counter(
        vehicle.get("make", {}).get("name")
        for vehicle in vehicles
    )

    years = Counter(
        vehicle.get("year")
        for vehicle in vehicles
    )

    print("Number of makes:", len(makes))
    print("Number of years:", len(years))
    print("Years:", sorted(years))

    print("\nTop 15 manufacturers:")
    for make, count in makes.most_common(15):
        print(f"{make}: {count}")

    print("\n=== DATA STRUCTURE ===")

    key_counts = flatten_keys(vehicles)

    for key, count in sorted(key_counts.items()):
        print(f"{key}: {count}/{len(vehicles)}")

    print("\n=== MISSING TOP-LEVEL FIELDS ===")

    all_fields = set()
    for vehicle in vehicles:
        all_fields.update(vehicle.keys())

    for field in sorted(all_fields):
        missing = sum(
            field not in vehicle or vehicle[field] is None
            for vehicle in vehicles
        )
        print(f"{field}: {missing} missing")

    print("\n=== DUPLICATE VEHICLES ===")

    identifiers = [
        (
            vehicle.get("make", {}).get("slug"),
            vehicle.get("model", {}).get("slug"),
            vehicle.get("year"),
            vehicle.get("trim", {}).get("slug"),
        )
        for vehicle in vehicles
    ]

    duplicates = len(identifiers) - len(set(identifiers))

    print("Duplicate make/model/year/trim combinations:", duplicates)


if __name__ == "__main__":
    main()