
# Data Schemas

This directory contains the PyArrow schemas defining the structure of the processed datasets.

Each schema specifies column names, data types, nullability, metadata, and record grain.

## Datasets

| Schema | Columns | Record Grain |
|---|---:|---|
| vehicle_configurations | 12 | One row per vehicle configuration |
| vehicle_markets | 2 | One row per vehicle configuration and country |
| vehicle_sources | 6 | One row per vehicle configuration and source |
| vehicle_specs | 17 | One row per vehicle configuration |

## Schema Files

- `vehicle_configurations.py`: Vehicle identity, make, model, year, trim, and variant.
- `vehicle_markets.py`: Country availability for each vehicle configuration.
- `vehicle_sources.py`: Source metadata, URLs, publishers, and access timestamps.
- `vehicle_specs.py`: Technical specifications using nested PyArrow structs and lists.

## Design Principles

- Explicit PyArrow data types.
- Nullable fields for optional information.
- Nested structures preserved without flattening.
- `unique_code` used as the vehicle configuration identifier.
- Separate datasets for different data grains.

## Schema Version

Current schema version: `1.0.0`
