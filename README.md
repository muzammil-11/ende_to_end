# Weather Batch Data Pipeline

## What This Does

A daily batch pipeline that pulls weather data from the Open-Meteo API (no API
key required) for a configurable list of cities. It cleans and validates the
data with pandas and Pandera, then loads it idempotently into a PostgreSQL
database. Apache Airflow orchestrates the daily schedule inside Docker.

## Tech Stack

| Layer | Tool |
|---|---|
| Data source | Open-Meteo API |
| Transformation | pandas |
| Validation | Pandera |
| Database | PostgreSQL |
| DB interface | SQLAlchemy + psycopg2 |
| Retry logic | Tenacity |
| Orchestration | Apache Airflow |
| Infrastructure | Docker + Docker Compose |
| Testing | pytest |

## Architecture

```
Open-Meteo API
      │
      ▼
  extract.py  ──► raw weather JSON
      │
      ▼
 transform.py ──► clean pandas DataFrame
      │
      ▼
  validation  ──► Pandera schema check
      │
      ▼
   load.py    ──► upsert into PostgreSQL
      │
      ▼
  PostgreSQL

  Entire flow orchestrated by Airflow (daily DAG)
```

## Setup

> Full setup instructions will be added as pipeline phases are completed.

1. Copy `.env.example` to `.env` and fill in your values.
2. Docker Compose instructions — TBD.
3. Airflow initialization — TBD.
