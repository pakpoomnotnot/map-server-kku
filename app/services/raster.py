from rio_tiler.io import COGReader
import rasterio

def get_tile(url: str, z: int, x: int, y: int):
    with COGReader(url) as cog:
        return cog.tile(x, y, z)


def get_point_value(url: str, lon: float, lat: float):
    with rasterio.open(url) as ds:
        row, col = ds.index(lon, lat)
        value = ds.read(1)[row, col]
        nodata = ds.nodata

    if value == nodata:
        return None

    return float(value)
