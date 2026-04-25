#二值化处理
import cv2
img=cv2.imread(r'C:\Users\14865\Desktop\001.jpg')
cv2.imshow('img',img)
ret,img2=cv2.threshold(img,150,255,cv2.THRESH_BINARY)
cv2.imshow('img2',img2)


#反二值化处理
ret,img3=cv2.threshold(img,150,255,cv2.THRESH_BINARY_INV)
cv2.imshow('img3',img3)


#截断阈值处理
ret,img4=cv2.threshold(img,150,255,cv2.THRESH_TRUNC)
cv2.imshow('img4',img4)

#超阈值零处理
ret,img5=cv2.threshold(img,150,255,cv2.THRESH_TOZERO_INV)
cv2.imshow('img5',img5)



#低阈值零处理
ret,img6=cv2.threshold(img,150,255,cv2.THRESH_TOZERO)
cv2.imshow('img6',img6)

#Otsu算法阈值处理
img=cv2.imread(r'C:\Users\14865\Desktop\001.jpg',cv2.IMREAD_GRAYSCALE)
cv2.imshow('img',img)
ret,img2=cv2.threshold(img,127,255,cv2.THRESH_BINARY)
cv2.imshow('img2',img2)
ret,img3=cv2.threshold(img,127,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
cv2.imshow('img3',img3)

#三角算法阈值处理
img=cv2.imread(r'C:\Users\14865\Desktop\001.jpg',cv2.IMREAD_GRAYSCALE)
cv2.imshow('img',img)
ret,img2=cv2.threshold(img,127,255,cv2.THRESH_BINARY)
cv2.imshow('img2',img2)
ret,img3=cv2.threshold(img,127,255,cv2.THRESH_BINARY+cv2.THRESH_TRIANGLE)
cv2.imshow('img3',img3)
ret,img4=cv2.threshold(img,127,255,cv2.THRESH_BINARY_INV+cv2.THRESH_TRIANGLE)
cv2.imshow('img4',img4)


#自适应阈值处理
img2=cv2.adaptiveThreshold(img,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,5,10)
cv2.imshow('img2',img2)




cv2.waitKey()





