import duckdb

con = duckdb.connect("weather.db")

reports = {
    "Daily max and min": """
        SELECT CAST(time AS DATE) AS day,
               MAX(temperature) AS max_temp,
               MIN(temperature) AS min_temp
        FROM weather
        GROUP BY day
        ORDER BY day
    """,
    "5 hottest hours": """
        SELECT time, temperature
        FROM weather
        ORDER BY temperature DESC
        LIMIT 5
    """,
    "Humid hours per day (above 80%)": """
        SELECT CAST(time AS DATE) AS day,
               COUNT(*) AS humid_hours
        FROM weather
        WHERE humidity > 80
        GROUP BY day
        ORDER BY day
    """,
}

for title, query in reports.items():
    print("\n" + title)
    print(con.execute(query).df())

con.close()
