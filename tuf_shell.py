import cv2
import mediapipe as mp
import pyautogui
import math
import os

# إعدادات
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils
sw, sh = pyautogui.size()

# دالة لحساب المسافة
def get_distance(p1, p2):
    return math.hypot(p1.x - p2.x, p1.y - p2.y)

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, img = cap.read()
    if not success: break
    
    img = cv2.flip(img, 1)
    results = hands.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    
    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            # النقاط المهمة
            idx_tip = hand.landmark[8]  # السبابة
            thumb_tip = hand.landmark[4] # الإبهام
            pinky_tip = hand.landmark[20] # الخنصر
            
            # 1. حركة الماوس
            x, y = int(idx_tip.x * sw), int(idx_tip.y * sh)
            pyautogui.moveTo(x, y)
            
            # 2. فزة الـ Click (قرب السبابة والإبهام)
            if get_distance(idx_tip, thumb_tip) < 0.05:
                pyautogui.click()
                pyautogui.sleep(0.3)
            
            # 3. فزة فتح الكيبورد (مثلاً: لمس السبابة للخنصر)
            if get_distance(idx_tip, pinky_tip) < 0.05:
                # onboard هو كيبورد افتراضي في لينكس، تأكد من تثبيته بـ sudo apt install onboard
                os.system("onboard &") 
                pyautogui.sleep(2) # تأخير عشان ما يفتحش 100 مرة

            mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)
            
    cv2.imshow("Kese7 Advanced Control", img)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()