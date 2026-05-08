import cv2
from mtcnn import MTCNN

# faceCascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

detector = MTCNN()

img = cv2.imread("images/img1.JPG")

# imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

faces = detector.detect_faces(img)

for face in faces:
    x,y,w,h = face["box"]
    cv2.rectangle(img, (x,y), (x+w, y+h), (230, 180, 50), 3)


# cv2.imshow("Output", img)

# cv2.waitKey(0)

#-------------------------------------------------------------------------------------------
# Using WebCam

cap = cv2.VideoCapture(1)

while True:
    success, frame = cap.read()
    faces = detector.detect_faces(frame)

    if not success or frame is None:
        print("Failed to read frame")
        break

    for face in faces:
        confidence = str(face["confidence"])
        print(face["keypoints"])
        x, y, w, h = face["box"]
        cv2.rectangle(frame, (x, y), (x + w, y + h), (230, 180, 50), 2)
        cv2.putText(frame,confidence,(x-10, y-10),cv2.FONT_HERSHEY_COMPLEX,1, (0,255,0),1  )

    cv2.imshow("Face Detection", frame)

    if cv2.waitKey(1) & 0xff == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()