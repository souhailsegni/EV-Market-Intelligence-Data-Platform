# EV Market Intelligence Platform

A data platform for exploring the electric vehicle market across countries, regions, brands, models, and time periods.

## Objective

Build a reliable data pipeline that combines EV specifications with market sales or registration data, then prepares trusted datasets for analysis and decision-making.

Example questions:
- Which brands and models lead each market?
- Which brands are growing or losing market share?
- How do vehicle specifications differ across brands and regions?
- How do EV market trends change over time?

## Technical Architecture

```mermaid
flowchart LR
    subgraph SOURCES["1. Data Sources"]
        direction TB
        VEH["EV specifications<br/>Brand · Model · Variant<br/>Battery · Range · Charging"]
        SALES["Market data<br/>Sales / registrations<br/>Country · Period · Brand · Model"]
        GEO["Geography and reference data<br/>Country · Region · Continent"]
    end

    subgraph INGESTION["2. Ingestion and Orchestration"]
        direction TB
        CONNECTORS["Python source connectors"]
        AIRFLOW["Apache Airflow<br/>Schedule · Retry · Backfill"]
        MANIFEST["Ingestion metadata<br/>Source · Run ID · Load time"]
        CONNECTORS --> AIRFLOW --> MANIFEST
    end

    subgraph LAKEHOUSE["3. Data Lakehouse"]
        direction TB
        BRONZE[("Bronze<br/>Raw source data<br/>MinIO / Amazon S3")]
        VALIDATE["Schema validation"]
        SILVER[("Silver<br/>Standardized data<br/>Parquet / Iceberg")]
        QUALITY["Data quality checks<br/>Keys · Nulls · Ranges<br/>Duplicates · Reconciliation"]
        QUARANTINE[("Quarantine<br/>Rejected records<br/>Failure reason and source")]
        GOLD[("Gold<br/>Curated analytics tables<br/>Apache Iceberg")]

        BRONZE --> VALIDATE --> SILVER --> QUALITY
        QUALITY -->|Pass| GOLD
        QUALITY -->|Fail| QUARANTINE
    end

    subgraph MODELING["4. Data Modeling"]
        direction TB
        DBT["dbt + SQL<br/>Transformations and tests"]
        DIMS["Dimensions<br/>Vehicle variant · Brand<br/>Country · Region · Date"]
        FACTS["Facts<br/>Vehicle specifications<br/>Market sales / registrations<br/>Market-level summaries"]
        DBT --> DIMS
        DBT --> FACTS
    end

    subgraph SERVING["5. Analytics and Consumption"]
        direction TB
        POSTGRES[("PostgreSQL<br/>Analytics serving layer")]
        SUPERSET["Apache Superset<br/>Dashboards and exploration"]
        ANALYSIS["Market analysis<br/>Growth · Market share<br/>Rankings · Comparisons"]
        AI["AI Market Analyst<br/>Planned for a later phase"]
        POSTGRES --> SUPERSET --> ANALYSIS
        POSTGRES -.-> AI
    end

    subgraph OBSERVABILITY["Pipeline Observability"]
        direction LR
        LOGS["Logs and run metadata"]
        METRICS["Freshness · Row counts<br/>Quality results · Duration"]
        ALERTS["Failure and quality alerts"]
        LOGS --> METRICS --> ALERTS
    end

    VEH --> CONNECTORS
    SALES --> CONNECTORS
    GEO --> CONNECTORS
    MANIFEST --> BRONZE
    GOLD --> DBT
    GOLD --> POSTGRES
    AIRFLOW -.-> LOGS
    QUALITY -.-> METRICS
    QUARANTINE -.-> ALERTS

    classDef source fill:#EAF2FF,stroke:#7398C6,color:#183A63
    classDef orchestration fill:#FFF2CC,stroke:#C9A227,color:#5B4800
    classDef storage fill:#E2F0D9,stroke:#7BA66A,color:#254B24
    classDef modeling fill:#EDE5F6,stroke:#987BB7,color:#49365F
    classDef serving fill:#FCE4D6,stroke:#D58B61,color:#713C1D
    classDef monitoring fill:#F2F2F2,stroke:#999999,color:#333333

    class VEH,SALES,GEO source
    class CONNECTORS,AIRFLOW,MANIFEST orchestration
    class BRONZE,VALIDATE,SILVER,QUALITY,QUARANTINE,GOLD storage
    class DBT,DIMS,FACTS modeling
    class POSTGRES,SUPERSET,ANALYSIS,AI serving
    class LOGS,METRICS,ALERTS monitoring

    style SOURCES fill:#F7FAFF,stroke:#A8BEDA
    style INGESTION fill:#FFFCF0,stroke:#D9C77A
    style LAKEHOUSE fill:#F7FBF4,stroke:#A9C69C
    style MODELING fill:#FBF8FF,stroke:#B8A3D0
    style SERVING fill:#FFF9F5,stroke:#DDB49B
    style OBSERVABILITY fill:#FAFAFA,stroke:#B5B5B5
```

## MVP Scope

1. Audit and select accessible datasets.
2. Ingest source data and preserve the raw records.
3. Validate, standardize, and transform datasets.
4. Build analytics-ready data models.
5. Expose curated data for dashboards and market analysis.
6. Track pipeline runs, data quality, and failures.

The AI Market Analyst is planned for a later phase, after the data pipeline and analytics models are reliable.

## Proposed Technology Stack

- **Python** — source connectors and ingestion
- **Apache Airflow** — orchestration and scheduling
- **MinIO / Amazon S3** — object storage
- **Parquet / Apache Iceberg** — analytical storage
- **dbt + SQL** — data transformations and modeling
- **Great Expectations** — data quality checks
- **PostgreSQL** — analytics serving layer
- **Apache Superset** — dashboards and exploration
- **Docker** — local development environment

The stack may be adjusted after the dataset audit and volume assessment.

## Data Layers

- **Bronze:** original source data
- **Silver:** standardized and validated data
- **Gold:** curated analytics tables

Invalid or inconsistent records are quarantined with a reason and source reference.

## Initial Data Domains

- EV specifications: brand, model, variant, battery, range, charging, and other available attributes
- Market data: sales or registrations by market, period, and available vehicle dimensions
- Geography: country, region, and continent
- Reference data: source definitions, units, and mappings

Exact schemas, keys, and table grain will be finalized after inspecting the selected datasets.

## Development Roadmap

1. Dataset discovery and audit
2. Data contract and data modeling
3. MVP ingestion and transformation pipeline
4. Data quality and observability
5. Analytics models and dashboards
6. AI Market Analyst

## Project Status

**Planning:** business objective and technical architecture drafted. Dataset selection and detailed data modeling are next.