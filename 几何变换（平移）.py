import cv2
import numpy as np
img=cv2.imread(r"C:\Users\14865\Desktop\111.jpg")
# cv2.imshow('img',img)
# height=img.shape[0]
# width=img.shape[1]
# dsize=(width,height)
# m=np.float32([[1,0,500],[0,1,50]])
# img2=cv2.warpAffine(img,m,dsize)
# cv2.imshow('imgx+100y+50',img2)
#缩放
# cv2.imshow('img',img)
# height=img.shape[0]
# width=img.shape[1]
# dsize=(width,height)
# m=np.float32([[0.5,0,0],[0,0.5,0]])
# img2=cv2.warpAffine(img,m,dsize)
# cv2.imshow('img0.5x+0.5y',img2)
#旋转
cv2.imshow('img',img)
height=img.shape[0]
width=img.shape[1]
dsize=(width,height)
m=cv2.getRotationMatrix2D((width/2,height/2),-60,0.5)
img2=cv2.warpAffine(img,m,dsize)
cv2.imshow('imgRotation',img2)



cv2.waitKey()