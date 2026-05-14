# Project Context: Weather Batch Data Pipeline

## Tech Stack
- **Language:** Python 3.11+
- **Data source:** Open-Meteo public API — no authentication required
- **Transformation:** pandas
- **Validation:** Pandera
- **Database:** PostgreSQL
- **DB interface:** SQLAlchemy 2.x + psycopg2-binary
- **Retry logic:** Tenacity
- **Orchestration:** Apache Airflow (runs in Docker)
- **Infrastructure:** Docker + Docker Compose
- **Testing:** pytest

## Folder Structure
```
├── src/          # Pipeline modules: extract.py, transform.py, load.py
├── tests/        # pytest test files
├── dags/         # Airflow DAG definitions
├── logs/         # Runtime logs (folder tracked via .gitkeep)
├── requirements.txt
├── .env.example
└── CLAUDE.md
```

## Module Responsibilities

Each source module has exactly one responsibility:

- **`extract.py`** — fetches raw data from the Open-Meteo API. No transformation logic.
- **`transform.py`** — cleans and reshapes raw data into a tidy DataFrame. No I/O.
- **`load.py`** — writes data to PostgreSQL only. No transformation logic.

Concerns must not bleed across modules.

## Idempotency Rule

The load step must upsert on `(city, date)`. Running the pipeline twice for the
same day must not produce duplicate rows.

## Build Discipline

- Build **one phase at a time**. Never scaffold the full pipeline in a single step.
- **Explain before you code**: always describe your approach, key decisions, and
  edge cases before writing any implementation. This keeps the build reviewable.

## Data Source Notes

- API base URL: `https://api.open-meteo.com/v1/forecast`
- No API key required.
- Open-Meteo accepts latitude/longitude, not city names — city coordinates must
  be resolved before calling the API.
