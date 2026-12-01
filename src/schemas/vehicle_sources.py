
import pyarrow as pa


VEHICLE_SOURCES_SCHEMA = pa.schema(
    [
        pa.field("unique_code", pa.string(), nullable=False),
        pa.field("source_type", pa.string(), nullable=False),
        pa.field("title", pa.string(), nullable=False),
        pa.field("url", pa.string(), nullable=False),
        pa.field(
            "accessed_at",
            pa.timestamp("us", tz="UTC"),
            nullable=False,
        ),
        pa.field("publisher", pa.string(), nullable=True),
    ],
    metadata={
        b"dataset": b"vehicle_sources",
        b"source": b"OpenEV Data",
        b"schema_version": b"1.0.0",
        b"record_grain": b"one row per vehicle configuration and source entry",
    },
)
