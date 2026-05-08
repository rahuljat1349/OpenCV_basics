import cv2
import numpy as np


img = cv2.imread("images/img2.JPG")

pts1 = np.float32([[20,30],[1120, 30],[20,1120],[1120,1120]])

width,height = 250, 350

pts2 = np.float32([[0,0],[width,0],[0,height],[width,height]])


matrix = cv2.getPerspectiveTransform(pts1, pts2)


img_output = cv2.warpPerspective(img, matrix, (width, height))



# cv2.imshow("Main Image", img_output)

# cv2.waitKey(0)


cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    pts1 = np.float32([[0, 260], [640, 260], [0, 400], [640, 400]])

    width, height = 450, 330

    pts2 = np.float32([[0, 0], [width, 0], [0, height], [width, height]])

    matrix = cv2.getPerspectiveTransform(pts1, pts2)

    vid_output = cv2.warpPerspective(frame, matrix, (width, height))

    cv2.imshow("Frame", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()