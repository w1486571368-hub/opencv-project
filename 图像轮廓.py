import cv2
import numpy as np
img=cv2.imread(r"C:\Users\14865\Desktop\004.png")
cv2.imshow('original',img)
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
ret,img2=cv2.threshold(gray,125,255,cv2.THRESH_BINARY)#二值化阈值处理
c,h=cv2.findContours(img2,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)#查找轮廓

for n in(range(3)):
    img3=np.zeros(img.shape,np.uint8)+255
    cv2.polylines(img3,[c[n]],True,(255,0,0),2)
    cv2.imshow('%s' % n,img3)

img4=np.zeros(img.shape,np.uint8)+255
img4=cv2.drawContours(img4,c,-1,(0,0,255),2)
cv2.imshow('Contours',img4)

img5=np.zeros(img.shape,np.uint8)+255
img5=cv2.drawContours(img4,c,-1,(0,0,255),2)
cv2.imshow('Contours',img5)
for n in range(len(c)):
    m=cv2.moments(c[n])
    print('轮廓%s的矩为：'%n,m)
    print('轮廓%s的面积为：'%n,m['m00'])

for n in range(len(c)):#轮廓的面积
    p=cv2.contourArea(c[n])
    print('轮廓%s的面积：'%n,p)

cv2.waitKey()
cv2.destroyAllWindows()
