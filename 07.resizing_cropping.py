import cv2

img = cv2.imread("./images/img1.JPG")


dimensions = img.shape

height = img.shape[0]
width  = img.shape[1]
channels = img.shape[2]

print("Image Dimensions :", dimensions)
print("Image Height :", height)
print("Image Width :", width)
print("Number Of Channels :", channels)
print("Image Shape :", img.shape)

# Resizing

imgResized = cv2.resize(img, (800, 1200)) # width comes first

imgCropped = img[600:2000, 400:1800]

cv2.imshow("Image", img)
cv2.imshow("Resized Image", imgResized)
cv2.imshow("Cropped Image", imgCropped)

cv2.waitKey(0)