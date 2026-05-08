import cv2
import os
cap = cv2.VideoCapture(0)
currentFrame = 0

os.mkdir("frames")
while True:
    success, frame = cap.read()
    cv2.imwrite("frames/"+"frame"+str(currentFrame)+".jpg", frame)
    currentFrame += 1

    cv2.imshow("Output", frame)

    if cv2.waitKey(1) & 0xff == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()