
import pyarrow as pa


VEHICLE_MARKETS_SCHEMA = pa.schema(
    [
        pa.field("unique_code", pa.string(), nullable=False),
        pa.field("country_code", pa.string(), nullable=False),
    ],
    metadata={
        b"dataset": b"vehicle_markets",
        b"source": b"OpenEV Data",
        b"schema_version": b"1.0.0",
        b"record_grain": b"one row per vehicle configuration and country",
        b"primary_key": b"unique_code,country_code",
    },
)
