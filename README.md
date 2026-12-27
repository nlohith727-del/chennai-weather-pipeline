# Chennai Weather Pipeline
ETL pipeline: Open-Meteo API -> pandas -> DuckDB -> SQL reports

## Run
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python pipeline.py
    python reports.py
