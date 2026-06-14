import rasterio
from rasterio.windows import from_bounds
from PIL import Image

from bhume import load
from bhume.geo import geom_to_imagery_crs

village = load(
    "data/34855_vadnerbhairav_chandavad_nashik"
)

with rasterio.open(village.boundaries_path) as src:

    geom = geom_to_imagery_crs(
        src,
        village.plot(1)
    )

    minx, miny, maxx, maxy = geom.bounds

    pad = 50

    window = from_bounds(
        minx - pad,
        miny - pad,
        maxx + pad,
        maxy + pad,
        transform=src.transform
    )

    arr = src.read(
        1,
        window=window
    )

    print(arr.shape)
    print(arr.min())
    print(arr.max())

Image.fromarray(arr).save("boundary_patch.png")