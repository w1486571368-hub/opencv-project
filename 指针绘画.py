import cv2
import numpy as np
img=np.zeros((600,800,3),np.uint8)+255
def draw(event,x,y,flag,param):
    global img
    if event==cv2.EVENT_MOUSEMOVE and flag==cv2.EVENT_FLAG_LBUTTON:
        cv2.circle(img,(x,y),2,(0,0,0),4)
    elif event==cv2.EVENT_LBUTTONDBLCLK:
        img=np.zeros((600,800,3),np.uint8)+255
    cv2.imshow('drawing',img)
cv2.namedWindow('drawing')
cv2.setMouseCallback('drawing',draw)
cv2.waitKey()