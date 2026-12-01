
import pyarrow as pa


# ============================================================
# Battery
# ============================================================

BATTERY_PRECONDITIONING_TYPE = pa.struct(
    [
        pa.field("supported", pa.bool_()),
        pa.field("modes", pa.list_(pa.string())),
    ]
)

BATTERY_WARRANTY_TYPE = pa.struct(
    [
        pa.field("capacity_retention_percent", pa.float64()),
        pa.field("distance_km", pa.int32()),
        pa.field("years", pa.int32()),
    ]
)

BATTERY_TYPE = pa.struct(
    [
        pa.field("chemistry", pa.string()),
        pa.field("cathode_material", pa.string()),
        pa.field("manufacturer", pa.string()),
        pa.field("module_count", pa.int32()),
        pa.field("pack_capacity_kwh_gross", pa.float64()),
        pa.field("pack_capacity_kwh_net", pa.float64()),
        pa.field("pack_voltage_max_v", pa.float64()),
        pa.field("pack_voltage_nominal_v", pa.float64()),
        pa.field("thermal_management", pa.string()),
        pa.field("heat_pump", pa.bool_()),
        pa.field("preconditioning", BATTERY_PRECONDITIONING_TYPE),
        pa.field("warranty", BATTERY_WARRANTY_TYPE),
    ]
)


# ============================================================
# Powertrain
# ============================================================

POWERTRAIN_MOTOR_TYPE = pa.struct(
    [
        pa.field("position", pa.string()),
        pa.field("power_kw", pa.float64()),
        pa.field("torque_nm", pa.float64()),
        pa.field("type", pa.string()),
    ]
)

POWERTRAIN_TRANSMISSION_TYPE = pa.struct(
    [
        pa.field("gears", pa.int32()),
        pa.field("type", pa.string()),
    ]
)

POWERTRAIN_TYPE = pa.struct(
    [
        pa.field("drivetrain", pa.string()),
        pa.field("system_power_kw", pa.float64()),
        pa.field("system_torque_nm", pa.float64()),
        pa.field("motors", pa.list_(POWERTRAIN_MOTOR_TYPE)),
        pa.field("transmission", POWERTRAIN_TRANSMISSION_TYPE),
    ]
)


# ============================================================
# Charging
# ============================================================

CHARGING_AC_TYPE = pa.struct(
    [
        pa.field("max_power_kw", pa.float64()),
        pa.field("phases", pa.int32()),
        pa.field("frequency_hz", pa.float64()),
        pa.field("notes", pa.string()),
    ]
)

CHARGING_DC_TYPE = pa.struct(
    [
        pa.field("architecture_voltage_class", pa.string()),
        pa.field("max_power_kw", pa.float64()),
        pa.field("notes", pa.string()),
    ]
)

CHARGING_PROTOCOLS_TYPE = pa.struct(
    [
        pa.field("dc", pa.list_(pa.string())),
        pa.field("plug_and_charge", pa.bool_()),
    ]
)

CHARGING_TIME_DC_TYPE = pa.struct(
    [
        pa.field("charger_power_kw", pa.float64()),
        pa.field("from_soc_percent", pa.float64()),
        pa.field("to_soc_percent", pa.float64()),
        pa.field("time_min", pa.float64()),
        pa.field("notes", pa.string()),
    ]
)

CHARGING_TIME_TYPE = pa.struct(
    [
        pa.field("dc", pa.list_(CHARGING_TIME_DC_TYPE)),
    ]
)

CHARGING_TYPE = pa.struct(
    [
        pa.field("ac", CHARGING_AC_TYPE),
        pa.field("dc", CHARGING_DC_TYPE),
        pa.field("protocols", CHARGING_PROTOCOLS_TYPE),
        pa.field("charging_time", CHARGING_TIME_TYPE),
    ]
)


# ============================================================
# Charge ports
# ============================================================

CHARGE_PORT_LOCATION_TYPE = pa.struct(
    [
        pa.field("side", pa.string()),
        pa.field("position", pa.string()),
    ]
)

CHARGE_PORT_TYPE = pa.struct(
    [
        pa.field("kind", pa.string()),
        pa.field("connector", pa.string()),
        pa.field("location", CHARGE_PORT_LOCATION_TYPE),
        pa.field("motorized", pa.bool_()),
    ]
)


# ============================================================
# Range
# ============================================================

RANGE_RATED_TYPE = pa.struct(
    [
        pa.field("cycle", pa.string()),
        pa.field("range_km", pa.float64()),
        pa.field("notes", pa.string()),
    ]
)

RANGE_TYPE = pa.struct(
    [
        pa.field("rated", pa.list_(RANGE_RATED_TYPE)),
    ]
)


# ============================================================
# Performance
# ============================================================

PERFORMANCE_TYPE = pa.struct(
    [
        pa.field("acceleration_0_100_kmh_s", pa.float64()),
        pa.field("acceleration_0_60_mph_s", pa.float64()),
        pa.field("top_speed_kmh", pa.float64()),
    ]
)


# ============================================================
# Dimensions
# ============================================================

DIMENSIONS_TYPE = pa.struct(
    [
        pa.field("length_mm", pa.float64()),
        pa.field("width_mm", pa.float64()),
        pa.field("height_mm", pa.float64()),
        pa.field("wheelbase_mm", pa.float64()),
        pa.field("ground_clearance_mm", pa.float64()),
        pa.field("width_with_mirrors_mm", pa.float64()),
    ]
)


# ============================================================
# Weights
# ============================================================

WEIGHTS_TYPE = pa.struct(
    [
        pa.field("curb_weight_kg", pa.float64()),
        pa.field("gross_vehicle_weight_kg", pa.float64()),
        pa.field("max_payload_kg", pa.float64()),
    ]
)


# ============================================================
# Body
# ============================================================

BODY_TYPE = pa.struct(
    [
        pa.field("doors", pa.int32()),
        pa.field("seats", pa.int32()),
        pa.field("rows", pa.int32()),
        pa.field("style", pa.string()),
        pa.field("platform", pa.string()),
        pa.field("drag_coefficient_cd", pa.float64()),
    ]
)


# ============================================================
# Capacity
# ============================================================

CAPACITY_TYPE = pa.struct(
    [
        pa.field("cargo_l", pa.float64()),
        pa.field("cargo_max_l", pa.float64()),
        pa.field("frunk_l", pa.float64()),
        pa.field("towing_braked_kg", pa.float64()),
        pa.field("towing_unbraked_kg", pa.float64()),
        pa.field("towing_vertical_load_kg", pa.float64()),
    ]
)


# ============================================================
# Pricing
# ============================================================

PRICING_MSRP_TYPE = pa.struct(
    [
        pa.field("amount", pa.float64()),
        pa.field("country", pa.string()),
        pa.field("currency", pa.string()),
        pa.field("year", pa.int32()),
    ]
)

PRICING_TYPE = pa.struct(
    [
        pa.field("msrp", pa.list_(PRICING_MSRP_TYPE)),
    ]
)


# ============================================================
# Availability
# ============================================================

AVAILABILITY_TYPE = pa.struct(
    [
        pa.field("status", pa.string()),
        pa.field("start_year", pa.int32()),
        pa.field("end_year", pa.int32()),
        pa.field("notes", pa.string()),
    ]
)


# ============================================================
# Software
# ============================================================

SOFTWARE_TYPE = pa.struct(
    [
        pa.field("os", pa.string()),
        pa.field("ota_supported", pa.bool_()),
    ]
)


# ============================================================
# V2X
# ============================================================

V2X_OUTLET_TYPE = pa.struct(
    [
        pa.field("count", pa.int32()),
        pa.field("kind", pa.string()),
        pa.field("location", pa.string()),
    ]
)

V2X_V2L_TYPE = pa.struct(
    [
        pa.field("supported", pa.bool_()),
        pa.field("max_power_kw", pa.float64()),
        pa.field("outlets", pa.list_(V2X_OUTLET_TYPE)),
    ]
)

V2X_TYPE = pa.struct(
    [
        pa.field("v2l", V2X_V2L_TYPE),
    ]
)


# ============================================================
# Wheels and tires
# ============================================================

WHEELS_RECOMMENDED_PRESSURE_TYPE = pa.struct(
    [
        pa.field("front_kpa", pa.float64()),
        pa.field("rear_kpa", pa.float64()),
    ]
)

WHEELS_TIRES_TYPE = pa.struct(
    [
        pa.field("standard_wheel_size_in", pa.float64()),
        pa.field("optional_wheel_sizes_in", pa.list_(pa.float64())),
        pa.field("recommended_pressure_kpa", WHEELS_RECOMMENDED_PRESSURE_TYPE),
        pa.field("tire_sizes", pa.list_(pa.string())),
    ]
)


# ============================================================
# Links
# ============================================================

LINKS_TYPE = pa.struct(
    [
        pa.field("configurator_url", pa.string()),
        pa.field("manufacturer_url", pa.string()),
    ]
)


# ============================================================
# Vehicle specifications schema
# ============================================================

VEHICLE_SPECS_SCHEMA = pa.schema(
    [
        pa.field("unique_code", pa.string(), nullable=False),

        # Required structures
        pa.field("battery", BATTERY_TYPE, nullable=False),
        pa.field("powertrain", POWERTRAIN_TYPE, nullable=False),
        pa.field("charging", CHARGING_TYPE, nullable=False),
        pa.field("charge_ports", pa.list_(CHARGE_PORT_TYPE), nullable=False),
        pa.field("range", RANGE_TYPE, nullable=False),

        # Optional structures
        pa.field("performance", PERFORMANCE_TYPE),
        pa.field("dimensions", DIMENSIONS_TYPE),
        pa.field("weights", WEIGHTS_TYPE),
        pa.field("body", BODY_TYPE),
        pa.field("capacity", CAPACITY_TYPE),
        pa.field("pricing", PRICING_TYPE),
        pa.field("availability", AVAILABILITY_TYPE),
        pa.field("software", SOFTWARE_TYPE),
        pa.field("v2x", V2X_TYPE),
        pa.field("wheels_tires", WHEELS_TIRES_TYPE),
        pa.field("links", LINKS_TYPE),
    ],
    metadata={
        b"dataset": b"vehicle_specs",
        b"source": b"OpenEV Data",
        b"schema_version": b"1.0.0",
        b"record_grain": b"one row per vehicle configuration",
        b"primary_key": b"unique_code",
    },
)
