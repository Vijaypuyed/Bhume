from PIL import Image
from bhume import load, patch_for_plot
from bhume.geo import open_imagery

village = load("data/34855_vadnerbhairav_chandavad_nashik")

with open_imagery(village.imagery_path) as src:
    for pn in list(village.plots.index)[:5]:
        patch = patch_for_plot(src, village.plot(pn), pad_m=50)
        Image.fromarray(patch.image).save(f"plot_{pn}.png")
        print(f"saved plot_{pn}.png")