import numpy as np

from PIL import Image
from shapely.geometry import MultiPolygon

from bhume import load, patch_for_plot
from bhume.geo import open_imagery, geom_to_imagery_crs

from skimage.draw import polygon_perimeter


def world_to_pixel(x, y, transform):
    col, row = ~transform * (x, y)
    return int(col), int(row)


village = load("data/34855_vadnerbhairav_chandavad_nashik")

with open_imagery(village.imagery_path) as src:

    plot = village.plot(1)

    patch = patch_for_plot(src, plot, pad_m=50)

    g = geom_to_imagery_crs(src, plot)

    mask = np.zeros(
        (patch.image.shape[0], patch.image.shape[1]),
        dtype=np.uint8
    )

    if isinstance(g, MultiPolygon):
        polys = g.geoms
    else:
        polys = [g]

    for poly in polys:

        rows = []
        cols = []

        for x, y in poly.exterior.coords:

            col, row = world_to_pixel(
                x,
                y,
                patch.transform
            )

            cols.append(col)
            rows.append(row)

        rr, cc = polygon_perimeter(
            rows,
            cols,
            shape=mask.shape
        )

        mask[rr, cc] = 255

    Image.fromarray(mask).save("polygon_boundary.png")

print("saved polygon_boundary.png")