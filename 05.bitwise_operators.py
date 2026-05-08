import cv2
import numpy as np

img1 = cv2.imread("./images/img1.JPG")
img2 = cv2.imread("./images/img2.JPG")

# AND operator

mask = np.zeros(img1.shape[:2], dtype="uint8")
cv2.circle(mask, (1500, 1500), 1000, 255, -1)



# final_and = cv2.bitwise_and(img1, img1, mask=mask)
#
# cv2.imshow("Output", final_and)
#
# cv2.waitKey(0)


# OR operator

# final_or = cv2.bitwise_or(img1, img2, mask=None)
#
# cv2.imshow("Output", final_or)
#
# cv2.waitKey(0)


# XOR operator

# final_xor = cv2.bitwise_xor(img1, img2, mask=None)
#
# cv2.imshow("Output", final_xor)
#
# cv2.waitKey(0)


# NOT operator

# final_not = cv2.bitwise_not(img1, mask=mask)
#
# cv2.imshow("Output", final_not)
#
# cv2.waitKey(0)

