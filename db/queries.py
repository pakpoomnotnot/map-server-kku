INSERT_RUN_SQL = """
INSERT INTO rain_forecast_run
(timestep, resolution, forecast_horizon, run_time, source_path, file_name)
VALUES (%s, %s, %s, %s, %s, %s)
ON CONFLICT (timestep, resolution, forecast_horizon, run_time)
DO UPDATE SET file_name = EXCLUDED.file_name
RETURNING id;
"""

INSERT_VALUE_SQL = """
INSERT INTO rain_forecast_value
(run_id, forecast_datetime, station_code, rainfall_mm)
VALUES (%s, %s, %s, %s)
ON CONFLICT DO NOTHING;
"""
