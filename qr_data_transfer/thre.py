import cv2
import numpy as np

cam=cv2.VideoCapture(0)


def thresholding_blue(frame,threshold_value):
    height,width=frame.shape
    for i in range(height):
       for j in range(width):
            if(frame[i][j]>threshold_value):
                 frame[i][j]=255
            else:
                frame[i][j]=0

    frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2RGB)
    height,width,cha=frame.shape
    for i in range(height):
       for j in range(width):
        if(frame[i][j][0]==255):
           frame[i][j]=[255,0,0]

    cv2.imshow("Thr",frame)

def thresholding_red(frame,threshold_value):
    ret,frame=cv2.threshold(frame,threshold_value,255,cv2.THRESH_BINARY)
    

    frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2RGB)
    height,width,cha=frame.shape
    for i in range(height):
       for j in range(width):
        if(frame[i][j][2]==255):
           frame[i][j]=[0,0,200]

    cv2.imshow("Thr",frame)
    

def thresholding_green(frame,threshold_value):
    ret,frame=cv2.threshold(frame,threshold_value,255,cv2.THRESH_BINARY)
    

    frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2RGB)
    height,width,cha=frame.shape
    for i in range(height):
       for j in range(width):
        if(frame[i][j][2]==255):
           frame[i][j]=[0,200,0]

    cv2.imshow("Thr",frame)

def thresholding_red_black(frame,threshold_value):

   #  ret,frame=cv2.threshold(frame,threshold_value,255,cv2.THRESH_BINARY)
    

    frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2RGB)

    height,width,cha=frame.shape

    for i in range(height):
       for j in range(width):
        if(frame[i][j][2]==255):
           frame[i][j]=[0,0,200]
        if(frame[i][j][2]==0):
           frame[i][j]=[0,200,0]

    cv2.imshow("Thr",frame)
    
def thresholding_red_green_blue(frame,threshold_value):

   #  ret,frame=cv2.threshold(frame,threshold_value,255,cv2.THRESH_BINARY)
    

    frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2RGB)

    height,width,cha=frame.shape

    for i in range(height):
       for j in range(width):
        if(frame[i][j][0]==255):
           frame[i][j]=[0,0,200]

        elif(frame[i][j][1]==0):
           frame[i][j]=[0,200,0]
           
        else:
           frame[i][j]=[200,0,0]
           

    cv2.imshow("Thr",frame)
    



while True:
    suc,frame=cam.read()
    
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    frame=cv2.flip(frame,1) 

   #  thresholding_red_black(frame,50)
    thresholding_red_green_blue(frame,0)
    if cv2.waitKey(1) == 27:  # press ESC to exit
     break

cam.release()
cv2.destroyAllWindows()