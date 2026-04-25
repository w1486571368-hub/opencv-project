import cv2
img=cv2.imread(r"C:\Users\14865\Desktop\111.jpg")
cv2.imshow('img',img)
while True:
    key=cv2.waitKey()
    if key==48:
        img2=img
    elif key==49:
        img2=cv2.flip(img,0)
    elif key==50:
        img2=cv2.flip(img,1)
    elif key==51:
        img2=cv2.flip(img,-1)
    cv2.imshow('fanzhuan',img2)