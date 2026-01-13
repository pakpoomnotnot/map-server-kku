from fastapi import APIRouter
from db.connection import get_connection

router = APIRouter(prefix="/rain", tags=["Rain"])

@router.get("/max-summary")
def max_rain_summary():
    conn = get_connection()
    cur = conn.cursor()

    sql_1h = """
    SELECT station_code, MAX(rainfall_mm) AS value
    FROM rain_forecast_value
    GROUP BY station_code
    ORDER BY value DESC
    """

    sql_3h = """
    WITH r AS (
      SELECT
        station_code,
        SUM(rainfall_mm) OVER (
          PARTITION BY station_code
          ORDER BY forecast_datetime
          ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ) AS value
      FROM rain_forecast_value
    )
    SELECT station_code, MAX(value) AS value
    FROM r
    GROUP BY station_code
    ORDER BY value DESC
    """

    sql_24h = """
    WITH r AS (
      SELECT
        station_code,
        SUM(rainfall_mm) OVER (
          PARTITION BY station_code
          ORDER BY forecast_datetime
          ROWS BETWEEN 23 PRECEDING AND CURRENT ROW
        ) AS value
      FROM rain_forecast_value
    )
    SELECT station_code, MAX(value) AS value
    FROM r
    GROUP BY station_code
    ORDER BY value DESC
    """

    def fetch(sql):
        cur.execute(sql)
        return [
            {"station": s, "value": float(v)}
            for s, v in cur.fetchall()
        ]

    result = {
        "max_1h": fetch(sql_1h),
        "max_3h": fetch(sql_3h),
        "max_24h": fetch(sql_24h),
    }

    cur.close()
    conn.close()
    return result
