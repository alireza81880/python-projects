import cv2

img=cv2.imread("a.jpg")
print(img.shape)
im=img[100:200,300:900]
#rgb_image=cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
blue_chanel=img[:,:,0]
cv2.imshow("roi image",blue_chanel)

cv2.imwrite("convert_to_png.png",img)
cv2.waitKey(0)
cv2.destroyAllWindows("rpi image")