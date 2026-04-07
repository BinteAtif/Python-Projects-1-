import cv2
image=cv2.imread("car.jpg")
gray=cv2.cvtColor(image,cv2.COLOR_BAYER_BG2GRAY)
cv2.imshow("Original Image", image)
cv2.imshow("Grayscale Image", gray)
cv2.waitKey(0.5)
cv2.destroyAllWindows()