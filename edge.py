import cv2
import numpy as np

img = cv2.imread('IMG_3945.jpg', cv2.IMREAD_GRAYSCALE)

#Sobel
sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
gradient_magnitude = cv2.magnitude(sobelx, sobely)
gradient_magnitude = cv2.convertScaleAbs(gradient_magnitude)

#Laplacian
laplacian = cv2.Laplacian(img, cv2.CV_64F)
laplacian_abs = cv2.convertScaleAbs(laplacian)

#Canny
blur = cv2.GaussianBlur(img, (5,5), 1)
edges = cv2.Canny(blur, threshold1=0, threshold2=65)

cv2.imshow("Cannny Edge Detection", edges)
cv2.waitKey(0)

cv2.imshow("Laplacian Edge Detection", laplacian_abs)
cv2.waitKey(0)

cv2.imshow("Sobel Edge Detection", gradient_magnitude)
cv2.waitKey(0)

cv2.destroyAllWindows()
