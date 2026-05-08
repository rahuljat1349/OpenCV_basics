import cv2

img1 = cv2.imread("./images/img1.JPG")
img2 = cv2.imread("./images/img2.JPG")


# finalImg = cv2.add(img1, img2)
# cv2.imshow("output", finalImg)

# weightedSum = cv2.addWeighted(img1, 0.4, img2, 0.4, 0)
#
# cv2.imshow("output", weightedSum)


# sub = cv2.subtract(img1, img2)
#
# cv2.imshow("Output", sub)


cv2.waitKey(0)