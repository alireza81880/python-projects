import cv2
import numpy as np
from joblib import load


clf=load("myclassifer.joblib")
img=cv2.imread("Validation/Cat/Cat (2).jpg")
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # تبدیل به تکرنگ
r_img = cv2.resize(gray_img, (32, 32))
r_img=cv2.resize(img,(32,32))
r_img=r_img/255.0
r_img=r_img.flatten()

print(clf.predict(np.array(r_img).reshape(1, -1)))