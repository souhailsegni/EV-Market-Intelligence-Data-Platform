
import json
from collections import Counter, defaultdict
from pathlib import Path

DATA_PATH = Path("data/raw/openev_vehicles.json")


def inspect_value(value, path, types, presence, array_lengths):
    types[path][type(value).__name__] += 1
    presence.add(path)

    if isinstance(value, dict):
        for key, child in value.items():
            child_path = f"{path}.{key}"
            inspect_value(
                child,
                child_path,
                types,
                presence,
                array_lengths,
            )

    elif isinstance(value, list):
        array_lengths[path].append(len(value))

        for item in value:
            inspect_value(
                item,
                f"{path}[]",
                types,
                presence,
                array_lengths,
            )


def main():
    with DATA_PATH.open(encoding="utf-8") as file:
        dataset = json.load(file)

    vehicles = dataset["vehicles"]

    types = defaultdict(Counter)
    record_presence = defaultdict(int)
    array_lengths = defaultdict(list)

    for vehicle in vehicles:
        presence = set()

        for key, value in vehicle.items():
            inspect_value(
                value,
                key,
                types,
                presence,
                array_lengths,
            )

        for path in presence:
            record_presence[path] += 1

    total = len(vehicles)

    print(f"\n=== FULL SCHEMA INSPECTION ===")
    print(f"Total vehicle records: {total}")

    for path in sorted(types):
        count = record_presence[path]
        type_summary = ", ".join(
            f"{name}: {number}"
            for name, number in types[path].items()
        )

        print(f"\n{path}")
        print(f"  Records containing path: {count}/{total}")
        print(f"  Observed types: {type_summary}")

        if path in array_lengths:
            lengths = array_lengths[path]
            print(
                f"  Array lengths: "
                f"min={min(lengths)}, "
                f"max={max(lengths)}, "
                f"empty={sum(n == 0 for n in lengths)}"
            )


if __name__ == "__main__":
    main()
