import cv2
import numpy as np

img = cv2.imread('IMG_5956.png')

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

m1 = cv2.inRange(hsv, (140, 70, 40), (179, 255, 255))
m2 = cv2.inRange(hsv, (0, 70, 40), (5, 255, 255))
mask = m1 | m2
cv2.imwrite("debug_mask.png", mask)
cv2.imwrite("debug_mask_m1.png", m1)
cv2.imwrite("debug_mask_m2.png", m2)


mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (51, 51)))
cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
car = max(cnts, key=cv2.contourArea)

solid = np.zeros_like(mask)
cv2.drawContours(solid, [car], -1, 255, cv2.FILLED)
solid = cv2.GaussianBlur(solid, (21, 21), 0)
_, solid = cv2.threshold(solid, 127, 255, cv2.THRESH_BINARY)

cnts, _ = cv2.findContours(solid, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
out = np.zeros_like(solid)
cv2.drawContours(out, [max(cnts, key=cv2.contourArea)], -1, 255, 3)
cv2.imwrite("car_silhouette.png", out)

img1 = cv2.imread("debug_mask.png", cv2.IMREAD_UNCHANGED)

if img1.ndim ==2:
    x = cv2.cvtColor(img1, cv2.COLOR_GRAY2BGRA)
elif img1.shape[2] == 3:
    x = cv2.cvtColor(img1, cv2.COLOR_BGR2BGRA)
else:
    x = img1.copy()

x[:, :, 3] = (255 * (x[:, :, :3] > 0).any(axis=2)).astype(np.uint8)

cv2.imwrite("no_background.png", x)