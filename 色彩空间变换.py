import cv2
img=cv2.imread(r"C:\Users\14865\Desktop\buliangren.jpg")
cv2.imshow('BGR',img)
#RGB色彩空间
img2=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
cv2.imshow('RGB',img2)

#GRAY色彩空间
img3=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
cv2.imshow('GRAY',img3)

#YCRCB色彩空间A
img4=cv2.cvtColor(img,cv2.COLOR_BGR2YCrCb)
cv2.imshow('YCRCB',img4)

#HSV色彩空间
img5=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
cv2.imshow('HSV',img5)
cv2.waitKey()