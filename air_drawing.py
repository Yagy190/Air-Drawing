import cv2
import mediapipe as mp
import numpy as np
import os
import time


# Camera

cap = cv2.VideoCapture(0)

width = 1280
height = 720

cap.set(3, width)
cap.set(4, height)


# Mediapipe

mpHands = mp.solutions.hands
hands = mpHands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
draw = mp.solutions.drawing_utils


# Canvas

canvas = np.zeros((height, width, 3), dtype=np.uint8)


# Colors

colors = {
    "Blue": (255,0,0),
    "Green": (0,255,0),
    "Red": (0,0,255),
    "Yellow": (0,255,255),
    "White": (255,255,255),
    "Black": (0,0,0)
}

currentColor = colors["Blue"]

brushThickness = 8
eraserThickness = 40

xp, yp = 0,0

saveCount = 0

os.makedirs("drawings", exist_ok=True)


# Finger Detection


tipIds = [4,8,12,16,20]

def fingersUp(lmList):

    fingers=[]

    # Thumb
    if lmList[tipIds[0]][1] > lmList[tipIds[0]-1][1]:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    for id in range(1,5):

        if lmList[tipIds[id]][2] < lmList[tipIds[id]-2][2]:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers


# Main Loop


while True:

    success,img = cap.read()

    if not success:
        break

    img=cv2.flip(img,1)

    rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

    result=hands.process(rgb)

    lmList=[]

    if result.multi_hand_landmarks:

        hand=result.multi_hand_landmarks[0]

        draw.draw_landmarks(img,hand,mpHands.HAND_CONNECTIONS)

        for id,lm in enumerate(hand.landmark):

            h,w,c=img.shape

            cx,cy=int(lm.x*w),int(lm.y*h)

            lmList.append((id,cx,cy))

        fingers=fingersUp(lmList)

        x1,y1=lmList[8][1],lmList[8][2]
        x2,y2=lmList[12][1],lmList[12][2]

        # Selection Mode
        if fingers[1] and fingers[2]:

            xp,yp=0,0

            cv2.rectangle(img,(x1,y1-20),(x2,y2+20),(255,0,255),cv2.FILLED)

            # Color buttons

            if y1<70:

                if 0<x1<150:
                    currentColor=colors["Blue"]

                elif 160<x1<310:
                    currentColor=colors["Green"]

                elif 320<x1<470:
                    currentColor=colors["Red"]

                elif 480<x1<630:
                    currentColor=colors["Yellow"]

                elif 640<x1<790:
                    currentColor=colors["Black"]

                elif 800<x1<950:
                    canvas=np.zeros((height,width,3),dtype=np.uint8)

                elif 960<x1<1110:

                    filename=f"drawings/drawing_{saveCount}.png"

                    cv2.imwrite(filename,canvas)

                    print("Saved:",filename)

                    saveCount+=1

        # Drawing Mode
        elif fingers[1] and not fingers[2]:

            cv2.circle(img,(x1,y1),10,currentColor,cv2.FILLED)

            if xp==0 and yp==0:

                xp,yp=x1,y1

            thickness=brushThickness

            if currentColor==colors["Black"]:
                thickness=eraserThickness

            cv2.line(img,(xp,yp),(x1,y1),currentColor,thickness)

            cv2.line(canvas,(xp,yp),(x1,y1),currentColor,thickness)

            xp,yp=x1,y1

    # Merge canvas

    gray=cv2.cvtColor(canvas,cv2.COLOR_BGR2GRAY)

    _,inv=cv2.threshold(gray,20,255,cv2.THRESH_BINARY_INV)

    inv=cv2.cvtColor(inv,cv2.COLOR_GRAY2BGR)

    img=cv2.bitwise_and(img,inv)

    img=cv2.bitwise_or(img,canvas)


    # Toolbar
    

    cv2.rectangle(img,(0,0),(150,70),colors["Blue"],-1)
    cv2.putText(img,"Blue",(30,45),0,1,(255,255,255),2)

    cv2.rectangle(img,(160,0),(310,70),colors["Green"],-1)
    cv2.putText(img,"Green",(180,45),0,1,(255,255,255),2)

    cv2.rectangle(img,(320,0),(470,70),colors["Red"],-1)
    cv2.putText(img,"Red",(360,45),0,1,(255,255,255),2)

    cv2.rectangle(img,(480,0),(630,70),colors["Yellow"],-1)
    cv2.putText(img,"Yellow",(490,45),0,1,(0,0,0),2)

    cv2.rectangle(img,(640,0),(790,70),(40,40,40),-1)
    cv2.putText(img,"Eraser",(655,45),0,1,(255,255,255),2)

    cv2.rectangle(img,(800,0),(950,70),(120,120,120),-1)
    cv2.putText(img,"Clear",(830,45),0,1,(255,255,255),2)

    cv2.rectangle(img,(960,0),(1110,70),(80,80,200),-1)
    cv2.putText(img,"Save",(995,45),0,1,(255,255,255),2)

    cv2.imshow("Air Canvas",img)

    key=cv2.waitKey(1)

    if key==27:
        break

cap.release()
cv2.destroyAllWindows()