import requests
import duckdb
import pandas as pd
def extract():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 13.08,
        "longitude": 80.27,
        "hourly": "temperature_2m,relative_humidity_2m",
        "timezone": "Asia/Kolkata",
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()["hourly"]

def transform(data):
    df = pd.DataFrame(data)
    df["time"] = pd.to_datetime(df["time"])
    df = df.rename(columns={
        "temperature_2m": "temperature",
        "relative_humidity_2m": "humidity",
    })
    df = df.dropna().drop_duplicates(subset="time")
    return df

def load(df):
    con = duckdb.connect("weather.db")
    con.execute("""
        CREATE TABLE IF NOT EXISTS weather (
            time TIMESTAMP PRIMARY KEY,
            temperature DOUBLE,
            humidity DOUBLE
        )
    """)
    con.execute("INSERT OR REPLACE INTO weather SELECT * FROM df")

    print(con.execute("""
        SELECT CAST(time AS DATE) AS day,
               ROUND(AVG(temperature), 1) AS avg_temp,
               ROUND(AVG(humidity), 1) AS avg_humidity
        FROM weather

        GROUP BY day
        ORDER BY day
    """).df())

    print("Total rows:", con.execute("SELECT COUNT(*) FROM weather").fetchone()[0])
    con.close()

data = extract()
df = transform(data)
load(df)
