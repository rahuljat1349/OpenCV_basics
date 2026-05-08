import cv2

path = r"./Images/img1.JPG"

img = cv2.imread(path, 0)

cv2.imshow("Output", img)

cv2.waitKey(0)

