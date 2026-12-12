import cv2
import numpy as np
from matplotlib import pyplot as plt
img=cv2.imread('a.jpg',cv2.IMREAD_GRAYSCALE)
cv2.imshow('IMAGE1',img)
plt.imshow(img,cmap='gray',interpolation='bicubic')
plt.plot([600,200],[200,300],'r',linewidth=5)#ابتدا و انتها خط و ضخامت خط 5
plt.show()
cv2.imwrite('imout.jpg',img)