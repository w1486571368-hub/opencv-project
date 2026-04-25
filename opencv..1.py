import numpy
import cv2
img=cv2.imread(r'c:\users\MR\Desktop\001.jpg')
cv2.imshow('001',img)
print(img.shape)
img2=numpy.zeros(img.shape)
img2[70:105,120:225 :]=225
img2[105:12,175:200 :]=225
img2[125:145,185:215 :]=225
cv2.imshow(' asd',img2)


cv2.imwrite('.\img2.jpg img2',img2)
img2=cv2.imread('.\img2.jpg')


img3=cv2.bitwise_and(img ,img2)
cv2.imshow('img3')
cv2.waitKey()
