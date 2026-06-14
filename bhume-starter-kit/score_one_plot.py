import numpy as np
from PIL import Image

polygon = Image.open("polygon_boundary.png")

boundary = Image.open("boundary_patch.png")

# polygon size पर resize
boundary = boundary.resize(
    polygon.size,
    Image.NEAREST
)

polygon = np.array(polygon)
boundary = np.array(boundary)

polygon_mask = polygon > 0
boundary_mask = boundary > 0

overlap = np.sum(
    polygon_mask & boundary_mask
)

total = np.sum(
    polygon_mask
)

score = overlap / max(total, 1)

print("overlap:", overlap)
print("total:", total)
print("score:", score)