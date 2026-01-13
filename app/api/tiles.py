from fastapi import APIRouter, Response, Query, HTTPException
from rio_tiler.io import COGReader
from rio_tiler.utils import render
from rio_tiler.errors import TileOutsideBounds
from urllib.parse import quote
import traceback

router = APIRouter()

@router.get("/{z}/{x}/{y}.png")
def tile(z: int, x: int, y: int, file: str = Query(...)):
    filename = quote(file, safe="")
    url = f"/vsicurl/http://10.101.111.123:8080/transfer_data/floodmap_result_ras/{filename}"

    try:
        with COGReader(url) as cog:
            tile = cog.tile(x, y, z)
            png = render(tile.data, tile.mask)

        return Response(png, media_type="image/png")

    except TileOutsideBounds:
        # ✅ กรณี tile อยู่นอก raster → ไม่ error
        return Response(status_code=204)

    except Exception:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Tile generation failed")
