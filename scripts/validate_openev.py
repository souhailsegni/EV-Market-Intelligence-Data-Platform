
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

DATA_PATH = Path("data/raw/openev_vehicles.json")

COUNTRY_CODE_PATTERN = re.compile(r"^[A-Z]{2}$")


def main():
    with DATA_PATH.open(encoding="utf-8") as file:
        vehicles = json.load(file)["vehicles"]

    print("\n=== MARKET VALIDATION ===")

    market_codes = [
        code
        for vehicle in vehicles
        for code in vehicle.get("markets", [])
    ]

    invalid_codes = sorted({
        code for code in market_codes
        if not isinstance(code, str)
        or not COUNTRY_CODE_PATTERN.fullmatch(code)
    })

    print("Total market entries:", len(market_codes))
    print("Distinct market codes:", len(set(market_codes)))
    print("Invalid-format codes:", invalid_codes)

    print("\nMost common market codes:")
    for code, count in Counter(market_codes).most_common(20):
        print(f"{code}: {count}")

    print("\n=== UNIQUE CODE FORMAT ===")

    malformed = []

    for vehicle in vehicles:
        code = vehicle.get("unique_code", "")
        parts = code.split(":")

        expected = [
            vehicle.get("make", {}).get("slug"),
            vehicle.get("model", {}).get("slug"),
            str(vehicle.get("year")),
        ]

        if len(parts) < 4 or parts[:3] != expected:
            malformed.append(code)

    print("Malformed codes:", len(malformed))
    for code in malformed[:10]:
        print(code)

    print("\n=== SOURCE URL VALIDATION ===")

    total_sources = 0
    missing_urls = 0
    invalid_urls = 0
    domains = Counter()

    for vehicle in vehicles:
        for source in vehicle.get("sources", []):
            total_sources += 1
            url = source.get("url")

            if not url:
                missing_urls += 1
                continue

            parsed = urlparse(url)

            if parsed.scheme not in ("http", "https") or not parsed.netloc:
                invalid_urls += 1
            else:
                domains[parsed.netloc] += 1

    print("Total source entries:", total_sources)
    print("Missing URLs:", missing_urls)
    print("Invalid URLs:", invalid_urls)

    print("\nTop source domains:")
    for domain, count in domains.most_common(15):
        print(f"{domain}: {count}")


if __name__ == "__main__":
    main()
