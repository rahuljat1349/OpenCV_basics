import cv2
import numpy as np

main_img = cv2.imread("images/img1.JPG")

# GrayScale

gray_img = cv2.cvtColor(main_img, cv2.COLOR_BGR2GRAY)

#-------------------------------------------------------------------
# Edge Detection

edge_img = cv2.Canny(main_img, 180, 300)

#-------------------------------------------------------------------
# Smoothing Technique -> gaussian Blur

gauss_img = cv2.GaussianBlur(main_img, (601,601), 0)


# Smoothing Technique -> average Blur & median blur

avg_blur = cv2.blur(main_img, (501,501))
med_blur = cv2.medianBlur(main_img, 201)


#-------------------------------------------------------------------
# Erosion

kernel = np.ones((21,21), np.uint8)

erod_img = cv2.erode(main_img, kernel, iterations=3)

# Dilation

dil_img = cv2.dilate(main_img, kernel, iterations=3)



cv2.imshow("Edged Image: ", erod_img)

cv2.waitKey(0)