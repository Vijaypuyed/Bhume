import rasterio

src = rasterio.open(
    "data/34855_vadnerbhairav_chandavad_nashik/boundaries.tif"
)

arr = src.read(1)

print("shape:", arr.shape)
print("min:", arr.min())
print("max:", arr.max())