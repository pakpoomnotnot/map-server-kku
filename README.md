# map-server-kku

Backend service for a rain forecast and flood map system. It does two jobs:

1. **Rain forecast ingestion**: downloads rain forecast CSV files from the data server and stores them in Supabase.
2. **Flood map API**: serves flood depth rasters as map tiles and returns flood depth at a given coordinate.
