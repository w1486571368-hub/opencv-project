import cv2
img=cv2.imread(r"C:\Users\14865\Desktop\001.jpg")
cv2.imshow('img',img)
img2=cv2.GaussianBlur(img,(5,5),5,5)
cv2.imshow('imgBlur',img2)
cv2.waitKey(0)