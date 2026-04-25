import cv2
scr1=cv2.imread(r"C:\Users\14865\Desktop\001.jpg")
scr2=cv2.imread(r"C:\Users\14865\Desktop\004.jpg")
img3=cv2.bitwise_and(scr1,scr2)
cv2.imshow('004',scr2)
cv2.imshow('done',img3)
cv2.waitKey(0)