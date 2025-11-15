import cv2

image = cv2.imread("example.png")

resized_image = cv2.resize(image, (400, 300), interpolation=cv2.INTER_LINEAR)

cv2.imshow("Resized Image", resized_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
