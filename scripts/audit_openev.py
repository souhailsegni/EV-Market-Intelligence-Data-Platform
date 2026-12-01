
import json
from collections import Counter, defaultdict
from pathlib import Path

DATA_PATH = Path("data/raw/openev_vehicles.json")


def main():
    with DATA_PATH.open(encoding="utf-8") as file:
        dataset = json.load(file)

    vehicles = dataset["vehicles"]

    print("\n=== UNIQUE CODE AUDIT ===")

    codes = [
        vehicle.get("unique_code")
        for vehicle in vehicles
    ]

    code_counts = Counter(codes)

    print("Total records:", len(vehicles))
    print("Unique codes:", len(code_counts))
    print("Missing codes:", sum(code is None for code in codes))
    print("Repeated codes:", sum(
        count > 1 for count in code_counts.values()
    ))

    print("\n=== COMPOSITE IDENTIFIER AUDIT ===")

    groups = defaultdict(list)

    for vehicle in vehicles:
        identifier = (
            vehicle.get("make", {}).get("slug"),
            vehicle.get("model", {}).get("slug"),
            vehicle.get("year"),
            vehicle.get("trim", {}).get("slug"),
        )
        groups[identifier].append(vehicle)

    duplicates = {
        key: records
        for key, records in groups.items()
        if len(records) > 1
    }

    print("Repeated combinations:", len(duplicates))
    print("Records in repeated combinations:", sum(
        len(records) for records in duplicates.values()
    ))

    for key, records in list(duplicates.items())[:5]:
        print("\nCombination:", key)

        for vehicle in records:
            print({
                "unique_code": vehicle.get("unique_code"),
                "variant": vehicle.get("variant"),
                "markets": vehicle.get("markets"),
            })

    print("\n=== MARKETS STRUCTURE ===")

    market_types = Counter(
        type(vehicle.get("markets")).__name__
        for vehicle in vehicles
    )

    print("Markets value types:", market_types)

    for vehicle in vehicles:
        markets = vehicle.get("markets")

        if markets:
            print("\nExample markets value:")
            print(json.dumps(markets, indent=2)[:2000])
            break

    print("\n=== EXACT RECORD DUPLICATES ===")

    serialized = [
        json.dumps(
            vehicle,
            sort_keys=True,
            ensure_ascii=False,
        )
        for vehicle in vehicles
    ]

    exact_counts = Counter(serialized)

    print(
        "Exact duplicate records:",
        sum(count - 1 for count in exact_counts.values() if count > 1)
    )


if __name__ == "__main__":
    main()
