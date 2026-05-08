import cv2
import numpy as np

# grayscale black bg (no functionality)
img0 = np.zeros((512,512))


# window with black bg
img = np.zeros((512,512,3), np.uint8)
img = cv2.imread("images/img2.JPG")

# drawing a line
img = cv2.line(img, (150, 150), (330, 330), (255, 150, 0), 3)
#----
img = cv2.line(img, (330, 150), (150, 330), (255, 150, 0), 3)
img = cv2.line(img, (150, 150), (330, 150), (255, 150, 0), 3)
img = cv2.line(img, (150, 150), (150, 330), (255, 150, 0), 3)
img = cv2.line(img, (150, 330), (330, 330), (255, 150, 0), 3)
img = cv2.line(img, (330, 150), (330, 330), (255, 150, 0), 3)


# drawing a rectangle

img = cv2.rectangle(img, (80, 80), (400,400), (100, 180, 40), 2)


# drawing a circle

img = cv2.circle(img, (240, 240), 90, (120,130,60), 3)


# drawing ellipse

# img = cv2.ellipse(img, (240, 240), (90, 120), 45, 180, 90, (130, 130, 40), 3)

# drawing a polygon

# vertex = np.array(([22,88],[66,55],[100,99],[88,121],[41,121]), np.int32)

# img = cv2.polylines(img, [vertex], True, (120,100, 60), 3)

# Writing texts

font = cv2.FONT_HERSHEY_COMPLEX

img = cv2.putText(img, "Jhonnyy", (700, 900), font, 5, (230, 290, 150), 3)

cv2.imshow("img", img)

cv2.waitKey(0)