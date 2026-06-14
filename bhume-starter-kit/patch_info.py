from bhume import load, patch_for_plot
from bhume.geo import open_imagery

village = load("data/34855_vadnerbhairav_chandavad_nashik")

with open_imagery(village.imagery_path) as src:
    patch = patch_for_plot(src, village.plot(1), pad_m=50)

print("Image shape:", patch.image.shape)
print("Transform:", patch.transform)
print("Bounds:", patch.bounds)
print("CRS:", patch.crs)