import cv2
import numpy as np
img = np.zeros((200,320,3),np.uint8)+255
cv2.rectangle(img,(90,90),(230,110),(0,0,0),2)
cv2.rectangle(img,(80,80),(240,120),(0,0,0),2)
cv2.rectangle(img,(70,70),(250,130),(0,0,0),2)
cv2.rectangle(img,(60,60),(260,140),(0,0,0),2)
cv2.rectangle(img,(50,50),(270,150),(0,0,0),2)
cv2.rectangle(img,(40,40),(280,160),(0,0,0),2)
cv2.rectangle(img,(30,30),(290,170),(0,0,0),2)
cv2.rectangle(img,(20,20),(300,180),(0,0,0),2)
cv2.rectangle(img,(10,10),(310,190),(0,0,0),2)
cv2.rectangle(img,(0,0),(320,200),(0,0,0),2)
cv2.imshow("陈思博",img)
cv2.waitKey()