from bhume import load
from bhume.geo import open_imagery, geom_to_imagery_crs
from shapely.affinity import translate

village = load("data/34855_vadnerbhairav_chandavad_nashik")

with open_imagery(village.imagery_path) as src:

    plot = village.plot(1)

    g = geom_to_imagery_crs(src, plot)

    shifted = translate(g, 10, 0)

    print("ORIGINAL")
    print(g.bounds)

    print()

    print("SHIFTED")
    print(shifted.bounds)