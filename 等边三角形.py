import numpy as np
import cv2
img=np.zeros((500,500,3),np.uint8)+255
pts=np.array([[100,20],[400,20],[250,230]],np.int32)
cv2.polylines(img,[pts],True,(255,0,0),5)
cv2.imshow('img',img)
cv2.waitKey(0)