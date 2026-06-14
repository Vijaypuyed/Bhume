from PIL import Image, ImageDraw
import numpy as np

from bhume import load, patch_for_plot
from bhume.geo import open_imagery, geom_to_imagery_crs


def world_to_pixel(x, y, transform):
    col, row = ~transform * (x, y)
    return int(col), int(row)


village = load("data/34855_vadnerbhairav_chandavad_nashik")

pn = 1

with open_imagery(village.imagery_path) as src:
    geom = village.plot(pn)

    patch = patch_for_plot(src, geom, pad_m=50)

    g3857 = geom_to_imagery_crs(src, geom)

    img = Image.fromarray(patch.image.copy())
    draw = ImageDraw.Draw(img)

    for poly in g3857.geoms:
        coords = []

        for x, y in poly.exterior.coords:
            col, row = world_to_pixel(x, y, patch.transform)
            coords.append((col, row))

        draw.line(coords, fill="red", width=2)

    img.save("overlay_plot_1.png")

print("saved overlay_plot_1.png")