import cv2

cam=cv2.VideoCapture(0)

while True:

    ret,frame=cam.read()
    if frame is None: break
    
    if cv2.waitKey(0)== ord("q"): break