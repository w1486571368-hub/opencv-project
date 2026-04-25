import cv2
import numpy as np
img=cv2.imread(r"C:\Users\14865\Desktop\jjy.jpg")
cv2.imshow( "jjy",img)

#缩放
img1=cv2.resize(img, (500,553))
cv2.namedWindow( "suofang",cv2.WINDOW_NORMAL)
cv2.imshow("suofang",img1)

#翻转
img2=cv2.flip(img, 0) #水平
img3=cv2.flip(img,1)#垂真
img4=cv2.flip(img,-1)#中心
cv2.namedWindow("shuiping",cv2.WINDOW_NORMAL)
cv2.imshow("shuiping",img2)
cv2.namedWindow("ghuizh1",cv2.WINDOW_NORMAL)
cv2.imshow("ghu1zh1",img3)
cv2.namedWindow("zhongxin",cv2.WINDOW_NORMAL)
cv2.imshow("zhongxin",img4)





cv2.waitKey()