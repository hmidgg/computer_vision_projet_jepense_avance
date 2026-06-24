import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
os.environ['QT_LOGGING_RULES'] = '*.debug=false;qt.qpa.*=false'

import cv2
import mediapipe as mp
import pyautogui
import math
import time

pyautogui.FAILSAFE = False
sw, sh = pyautogui.size()

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

last_x, last_y = 0, 0
DEADZONE = 15
hover_time = 0
DWELL_THRESHOLD = 25
kb_visible = False

def toggle_keyboard(show):
    state = "true" if show else "false"
    os.system(f"gsettings set org.gnome.desktop.a11y.applications screen-keyboard-enabled {state}")

cap = cv2.VideoCapture(0, cv2.CAP_V4L2)

if not cap.isOpened():
    exit()

cv2.namedWindow(" Control", cv2.WINDOW_NORMAL)
cv2.setWindowProperty("Control", cv2.WND_PROP_TOPMOST, 1)

while True:
    success, img = cap.read()
    if not success or img is None:
        continue
    
    img = cv2.flip(img, 1)
    img_h, img_w, _ = img.shape
    results = hands.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    
    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        idx_tip = hand.landmark[8]
        thumb_tip = hand.landmark[4]
        pinky_tip = hand.landmark[20]
        
        curr_x = int(idx_tip.x * sw)
        curr_y = int(idx_tip.y * sh)
        
        dist_moved = math.hypot(curr_x - last_x, curr_y - last_y)
        
        if dist_moved > DEADZONE:
            pyautogui.moveTo(curr_x, curr_y)
            last_x, last_y = curr_x, curr_y
            hover_time = 0
        else:
            hover_time += 1
            cv2.circle(img, (int(idx_tip.x * img_w), int(idx_tip.y * img_h)), 
                       min(hover_time * 2, 60), (0, 255, 0), 2)
            if hover_time >= DWELL_THRESHOLD:
                pyautogui.click()
                hover_time = 0
            
        if math.hypot(thumb_tip.x - pinky_tip.x, thumb_tip.y - pinky_tip.y) < 0.05:
            kb_visible = not kb_visible
            toggle_keyboard(kb_visible)
            time.sleep(1)

        mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Kese7 Control", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

toggle_keyboard(False)
cap.release()
cv2.destroyAllWindows()