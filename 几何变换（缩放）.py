import cv2
img=cv2.imread(r"C:\Users\14865\Desktop\buliangren.jpg")
sc=[1,0.2,0.5,1.5,2]
cv2.imshow('showimg',img)
while True:
    key=cv2.waitKey()
    if 48<=key<=52:
        x=y=sc[key-48]
        img2=cv2.resize(img,None,fx=x,fy=y)
        cv2.imshow('showimg',img2)