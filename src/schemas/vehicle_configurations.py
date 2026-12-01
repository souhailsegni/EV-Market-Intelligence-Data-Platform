
import pyarrow as pa


VEHICLE_CONFIGURATIONS_SCHEMA = pa.schema(
    [
        pa.field("unique_code", pa.string(), nullable=False),
        pa.field("make_slug", pa.string(), nullable=False),
        pa.field("make_name", pa.string(), nullable=False),
        pa.field("model_slug", pa.string(), nullable=False),
        pa.field("model_name", pa.string(), nullable=False),
        pa.field("year", pa.int32(), nullable=False),
        pa.field("trim_slug", pa.string(), nullable=False),
        pa.field("trim_name", pa.string(), nullable=False),
        pa.field("variant_slug", pa.string(), nullable=True),
        pa.field("variant_name", pa.string(), nullable=True),
        pa.field("variant_kind", pa.string(), nullable=True),
        pa.field("vehicle_type", pa.string(), nullable=False),
    ],
    metadata={
        b"dataset": b"vehicle_configurations",
        b"source": b"OpenEV Data",
        b"schema_version": b"1.0.0",
        b"record_grain": b"one row per vehicle configuration",
        b"primary_key": b"unique_code",
    },
)
