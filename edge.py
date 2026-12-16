import cv2
import numpy as np

img = cv2.imread('IMG_5954.jpeg', cv2.IMREAD_GRAYSCALE)
sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
gradient_magnitude = cv2.magnitude(sobelx, sobely)
gradient_magnitude = cv2.convertScaleAbs(gradient_magnitude)

img1 = gradient_magnitude

_, binary = cv2.threshold(img1, 40, 255, cv2.THRESH_BINARY) #threshold edge map

kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25,25)) #closing the gaps so that outline becomes one
closed = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)

contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE) #to find outermost contours

car = max(contours, key=cv2.contourArea)

out = np.zeros_like(img1)
cv2.drawContours(out, [car], -1, 255, 2)

cv2.imshow("Sobel Edge", gradient_magnitude)
cv2.waitKey(0)

cv2.imshow("Car Outline.jpg", out)
cv2.waitKey(0)
