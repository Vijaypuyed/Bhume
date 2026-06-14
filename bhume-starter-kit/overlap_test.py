import rasterio

from bhume import load, patch_for_plot

village = load("data/34855_vadnerbhairav_chandavad_nashik")

with rasterio.open(
    village.boundaries_path
) as src:

    patch = patch_for_plot(
        src,
        village.plot(1),
        pad_m=50
    )

    print("shape:", patch.image.shape)