from bhume import load, patch_for_plot
from bhume.geo import open_imagery

village = load("data/34855_vadnerbhairav_chandavad_nashik")

pn = village.plots.index[0]

with open_imagery(village.imagery_path) as src:
    patch = patch_for_plot(src, village.plot(pn), pad_m=50)

print(type(patch))
print(dir(patch))