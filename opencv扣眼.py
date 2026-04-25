import cv2
scr1=cv2.imread(r"C:\Users\14865\Desktop\001.jpg")
scr1[50:150,180:550]=0
scr1[100:300,350:450]=0
scr1[200:300,400:500]=0
cv2.imshow('dama',scr1)
cv2.waitKey(0)