import numpy as np
import cv2
img=np.zeros((600,800,3),np.uint8)+255
cv2.line(img,(400,50),(400,550),(0,0,0),4)
cv2.line(img,(150,300),(650,300),(0,0,0),4)
cv2.circle(img,(400,300),50,(0,0,0),-2)
cv2.circle(img,(400,300),100,(0,0,0),15)
cv2.circle(img,(400,300),150,(0,0,0),15)
cv2.circle(img,(400,300),200,(0,0,0),15)


font=cv2.FONT_HERSHEY_COMPLEX
cv2.putText(img,'4',(590,300),font,1,(0,255,0),3)
cv2.putText(img,'5',(565,300),font,1,(0,255,0),3)
cv2.putText(img,'6',(540,300),font,1,(0,255,0),3)
cv2.putText(img,'7',(515,300),font,1,(0,255,0),3)
cv2.putText(img,'8',(490,300),font,1,(0,255,0),3)
cv2.putText(img,'9',(460,300),font,1,(0,255,0),3)
cv2.putText(img,'4',(190,300),font,1,(0,255,0),3)
cv2.putText(img,'5',(215,300),font,1,(0,255,0),3)
cv2.putText(img,'6',(245,300),font,1,(0,255,0),3)
cv2.putText(img,'7',(270,300),font,1,(0,255,0),3)
cv2.putText(img,'8',(295,300),font,1,(0,255,0),3)
cv2.putText(img,'9',(320,300),font,1,(0,255,0),3)
cv2.imshow("img",img)
cv2.waitKey()