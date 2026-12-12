import numpy as np
import cv2
import glob
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from joblib import dump
feature_vectors=[]
all_labels=[]

for i,address in enumerate(glob.glob("setdata\**\*.jpg")):

    img=cv2.imread(address)
    img=cv2.resize(img,(32,32))
    img=img/255.0
    img=img.flatten()
    feature_vectors.append(img)
    labels=address.split("\\")[1]
    all_labels.append(labels)
    if i%100==0:
        print(f"[info] {i}/1000 processed")

feature_vectors=np.array(feature_vectors)
X_train,X_test,y_train,y_test=train_test_split(feature_vectors,all_labels,test_size=0.2)

clf=KNeighborsClassifier()
clf.fit(X_train,y_train)
accurecy=clf.score(X_test,y_test)
print("accurecy: {:.2f}".format(accurecy*100))

dump(clf,"myclassifer.joblib")