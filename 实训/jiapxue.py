import cv2
cap=cv2.VideoCapture(0)
if not cap.isOpened():
    pprint("无法打开摄像头")
    exit()
    vc=VideoCapture('./2wck.mp4')
    fps = vc.get(cv2.CAP_PROR_FPS)
    size= (int(vc.get(cv2.CAP_PROP_FRAME_WIDTH)),  # 获取视频的宽度
           int(vc.get(cv2.CAP_PROP_FRAME_HEIGHT)),)
    read_video = cv2.VideoWriter("2001.mp4", cv2.VideoWriter_fourcc('X','V','I','D'), 20, size)
    num=0
    while True:
        ret,frame=cap.read()
        if not ret:
            break


        read_video.write(frame)
        num=num+1
        if num > 1000 : break
        #显示帧视频
        cv2.imshow('frame', frame)
        if cv2.waitkey(1) == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()

