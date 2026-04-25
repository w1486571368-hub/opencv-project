import cv2
import numpy as np
img=cv2.imread(r'C:\Users\MR\Desktop\meinv.PNG')
cv2.imshow('img',img)
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)#转为灰度图
ret,imgthresh=cv2.threshold(gray,0,255,
                            cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)#Otsu算法阈值处理
kernel=np.ones((3,3),np.uint8)
imgopen=cv2.morphologyEx(imgthresh,cv2.MORPH_OPEN,
                         kernel,iterations=2)#形态变换：开运算
#分水岭算法distanceTransform函数
imgdist=cv2.distanceTransform(imgopen,cv2.DIST_L2,5)#距离转换
cv2.imshow('distance',imgdist)#显示距离转换结果
cv2.waitKey()
imgbg=cv2.dilate(imgopen,kernel,iterations=3)
imgdist=cv2.distanceTransform(imgopen,cv2.DIST_L2,0)
ret,imgfg=cv2.threshold(imgdist,
                        0.7*imgdist.max(),255,2)
imgfg
