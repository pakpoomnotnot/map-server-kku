from db.supabase_client import supabase

res = supabase.table("rain_forecast_value").select("*").limit(1).execute()
print(res.data)
