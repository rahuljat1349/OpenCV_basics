import cv2

path = "./videos/vid1.mp4"

vidObj = cv2.VideoCapture(path)

while True:
    success, img = vidObj.read()
    cv2.imshow("Output", img)
    if cv2.waitKey(20) & 0xff == ord("q"):
        break
