import cv2

img1 = cv2.imread("images/img1.JPG")
img2 = cv2.imread("images/img2.JPG")

img3 = cv2.imread("images/img3.JPG")

# Concatenate Images of same width vertically

v_img = cv2.vconcat([img1, img2])

h_img = cv2.hconcat([img1, img2])



cv2.imshow("Output", h_img)

cv2.waitKey(0)