import cv2
import os
import glob

original = cv2.imread("images/img2.JPG")

b,g,r = cv2.split(original)

# cv2.imshow("Blue", b)
# cv2.imshow("Green", g)
# cv2.imshow("Red", r)

merged = cv2.merge((b,g,r))

cv2.imshow("Merged", merged)

cv2.waitKey(0)