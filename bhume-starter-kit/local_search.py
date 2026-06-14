from bhume import load
from bhume.geo import open_imagery, geom_to_imagery_crs
from shapely.affinity import translate

village = load(
    "data/34855_vadnerbhairav_chandavad_nashik"
)

with open_imagery(village.imagery_path) as src:

    plot = village.plot(1)

    geom = geom_to_imagery_crs(src, plot)

    shifted = translate(
        geom,
        xoff=10,   # 10 meter east
        yoff=5     # 5 meter north
    )

    print("ORIGINAL")
    print(geom.bounds)

    print()

    print("SHIFTED")
    print(shifted.bounds)