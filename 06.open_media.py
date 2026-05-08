import cv2

path = "./videos/vid1.mp4"

vidObj = cv2.VideoCapture(path)

while True:
    success, img = vidObj.read()
    cv2.imshow("Output", img)
    if cv2.waitKey(20) & 0xff == ord("q"):
        break

vidObj.release()
cv2.destroyAllWindows()

# open webcam
cap = cv2.VideoCapture(1)

cap.set(3,900) # width id is 3
cap.set(4, 1600) # height id is 4
cap.set(10, 60) # brightness id is 10


while True:
    success, img = cap.read()
    cv2.imshow("Output", img)
    if cv2.waitKey(1) & 0xff == ord("q"):
        break
