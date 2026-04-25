import cv2
import matplotlib.pyplot as plt
#用hist函数绘制直方图
img=cv2.imread(r"C:\Users\14865\Desktop\001.jpg")
cv2.imshow("img",img)
plt.hist(img.ravel(),256)
plt.show()
#用calcHist函数查找直方图
histb=cv2.calcHist([img],[0],None,[256],[0,255])#计算B通道直方图
histg=cv2.calcHist([img],[0],None,[256],[0,255])#G
histr=cv2.calcHist([img],[0],None,[256],[0,255])#R
plt.plot(histb,color='b')#蓝色
plt.plot(histg,color='g')#绿色
plt.plot(histr,color='r')#绘制通道直方图，红色
plt.show()
#应用掩模的直方图
import numpy as np
w,h,d=img.shape
mask=np.zeros((w,h), np.uint8)
w1=np.int0(w/4)
w2=np.int0(w*0.75)
h1=np.int0(h/4)
h2=np.int0(h*0.75)
mask[w1:w2,h1:h2]=255
cv2.imshow('mask',mask)
histb=cv2.calcHist([img],[0],mask,[256],[0,255])#计算B通道直方图
histg=cv2.calcHist([img],[1],mask,[256],[0,255])#计算g通道直方图
histr=cv2.calcHist([img],[2],mask,[256],[0,255])#计算r通道直方图
plt.plot(histb,color='b')
plt.plot(histg,color='g')
plt.plot(histr,color='r')
plt.show()

#numpy中的直方图
histb,e1=np.histogram(img[0].ravel(),256,[0,256])#计算b通道直方图
histg,e2=np.histogram(img[1].ravel(),256,[0,256])#计算g通道直方图
histr,e3=np.histogram(img[2].ravel(),256,[0,256])#计算r通道直方图
plt.plot(histb,color='b')
plt.plot(histg,color='g')
plt.plot(histr,color='r')
plt.show()


#普通直方图均衡化
img=cv2.imread(r"C:\Users\14865\Desktop\001.jpg",0)
plt.figure('原图的直方图')
plt.hist(img.ravel(),256)#绘制原直方图
img2=cv2.equalizeHist(img)
cv2.imshow('img2',img2)
plt.figure('均值化后的的直方图')
plt.hist(img2.ravel(),256)
plt.show()

#限制对比度自是ing直方图均衡化
clahe=cv2.createCLAHE(clipLimit=5)
img3=clahe.apply(img)
cv2.imshow('CLAHE',img3)
cv2.waitKey()
#opencv中的二维直方图
import cv2
img=cv2.imread(r"C:\Users\14865\Desktop\001.jpg")
cv2.imshow('original',img)
img4=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
hist=cv2.calcHist([img4],[0,1],None,
                  [180,256],[0,180,0,256])
cv2.imshow('2Dhist',hist)
cv2.waitKey()
#numpy中的二维直方图
img=cv2.imread(r"C:\Users\14865\Desktop\001.jpg")
img5=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
h,s,v=cv2.split(img5)
hist,x,y=np.histogram2d(h.ravel(),s.ravel(),
                        [180,256],[[0,180],[0,256]])#计算颜色直方图
cv2.imshow('2Dhist',hist)#显示灰度颜色直方图

plt.imshow(hist,interpolation='nearest')
plt.show()
cv2.waitKey()
