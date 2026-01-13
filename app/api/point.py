from fastapi import APIRouter, Query
from app.config import BASE_RASTER_URL
from app.services.raster import get_point_value
import urllib.parse

router = APIRouter()

@router.get("")
def point(
    lon: float,
    lat: float,
    file: str = Query(..., description="Raster filename (.vrt recommended)")
):
    filename = urllib.parse.unquote(file)
    url = f"{BASE_RASTER_URL}/{filename}"

    value = get_point_value(url, lon, lat)

    return {
        "lon": lon,
        "lat": lat,
        "depth_m": value
    }
