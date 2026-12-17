import cv2
import numpy as np

img = cv2.imread('IMG_5958_manipulated.png', cv2.IMREAD_GRAYSCALE)
blur = cv2.GaussianBlur(img, (5,5), 100)
edges = cv2.Canny(blur, threshold1=40, threshold2=80)

img1 = edges

_, binary = cv2.threshold(img1, 40, 255, cv2.THRESH_BINARY) 

kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25,25))
closed = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)

contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

car = max(contours, key=cv2.contourArea)

out = np.zeros_like(img1)
cv2.drawContours(out, [car], -1, 255, 2)

cv2.imshow("Car Outline.jpg", out)
cv2.imwrite("Car Outlint.jpg", out)
cv2.waitKey(0)
