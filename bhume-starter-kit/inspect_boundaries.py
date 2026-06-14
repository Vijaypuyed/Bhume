import rasterio

src = rasterio.open(
    "data/34855_vadnerbhairav_chandavad_nashik/boundaries.tif"
)

print("CRS:", src.crs)
print("Shape:", src.width, src.height)
print("Bands:", src.count)

arr = src.read(1)

print("Min:", arr.min())
print("Max:", arr.max())
print("Unique sample:", sorted(set(arr.flatten()))[:20])