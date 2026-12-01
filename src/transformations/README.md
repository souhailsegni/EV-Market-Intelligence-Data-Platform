
# Data Transformations

This directory contains the transformation logic for converting raw OpenEV JSON data into structured PyArrow tables.

## Components

| File | Responsibility |
|---|---|
| `vehicle_configurations.py` | Transforms vehicle identity and configuration data |
| `vehicle_markets.py` | Expands vehicle market availability into individual country records |
| `vehicle_sources.py` | Extracts vehicle source references and metadata |
| `vehicle_specs.py` | Transforms technical specifications while preserving nested structures |
| `pipeline.py` | Coordinates loading and execution of all four transformations |

## Pipeline Flow

1. Load raw JSON data.
2. Extract vehicle records.
3. Execute the four dataset transformations.
4. Return four PyArrow tables.

## Current Execution Results

Source: OpenEV Data

| Dataset | Rows | Columns |
|---|---:|---:|
| vehicle_configurations | 1,189 | 12 |
| vehicle_markets | 6,579 | 2 |
| vehicle_sources | 1,406 | 6 |
| vehicle_specs | 1,189 | 17 |
| **Total** | **10,363** | — |

## Validation

- Required fields validation.
- Duplicate key detection.
- Nested structure validation.
- PyArrow schema enforcement.
- 24 automated tests passing.

## Current Status

Transformation pipeline implemented and successfully tested.

Output format: PyArrow tables.

Parquet storage: Pending.
