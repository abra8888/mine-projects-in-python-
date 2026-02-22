import cv2

face_casade = cv2.CascadeClassifier('haaecascade_frontalface_defacult.xml')

img = cv2.imread('test.jpg')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

faces = face_casade.detectMultiScale(gray, 1.1, 4)

for (x, y, w, h) in faces:
    cv2.rectangle(img, (x,y),(x,y,w,h),(255, 0 ,0), 2)

cv2.imshow('img',img)
cv2.waitKey()

cv2.imwrite("face_detected.jpg", img)