#均值滤波
import cv2
img=cv2.imread(r'C:\Users\14865\Desktop\001.jpg')
cv2.imshow('img',img)
img2=cv2.blur(img,(20,20))
cv2.imshow('imgBlur',img2)

#高斯滤波
img3=cv2.GaussianBlur(img,(5,5),0,0)
cv2.imshow('img3',img3)

#方框滤波
img4=cv2.boxFilter(img,-1,(3,3),normalize=False)
cv2.imshow('img4',img4)

#中值滤波
img5=cv2.medianBlur(img,21)
cv2.imshow('img5',img5)


#双边滤波
img6=cv2.bilateralFilter(img,20,100,100)
cv2.imshow('img6',img6)
cv2.waitKey()