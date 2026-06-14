import cv2
from PIL import Image

img = cv2.imread("patch_example.png")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

edges = cv2.Canny(gray, 50, 150)

Image.fromarray(edges).save("edges.png")

print("saved edges.png")