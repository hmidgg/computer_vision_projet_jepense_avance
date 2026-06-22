import cv2
import mediapipe as mp
import pyautogui
import os
import math

# إعدادات النظام
pyautogui.FAILSAFE = False
sw, sh = pyautogui.size()
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# متغيرات التنعيم والتوقيت
prev_x, prev_y = 0, 0
SMOOTHING = 5  # قوة تنعيم الحركة
hover_time = 0
DWELL_THRESHOLD = 20 # الوقت اللازم للضغط (كلما زاد، زاد الوقت المطلوب)

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, img = cap.read()
    if not success: break
    
    img = cv2.flip(img, 1)
    img_h, img_w, _ = img.shape
    results = hands.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    
    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            idx_tip = hand.landmark[8]
            thumb_tip = hand.landmark[4]
            pinky_tip = hand.landmark[20]
            
            # 1. حركة الماوس الناعمة (Moving Average)
            curr_x = int(idx_tip.x * sw)
            curr_y = int(idx_tip.y * sh)
            
            # تطبيق التنعيم
            smooth_x = prev_x + (curr_x - prev_x) / SMOOTHING
            smooth_y = prev_y + (curr_y - prev_y) / SMOOTHING
            
            pyautogui.moveTo(smooth_x, smooth_y)
            
            # 2. نظام الدائرة (Dwell Click)
            # نحسب المسافة بين الحركة الحالية والسابقة لمعرفة إذا توقفت اليد
            dist = math.hypot(smooth_x - prev_x, smooth_y - prev_y)
            
            if dist < 5: # إذا كانت اليد شبه ثابتة
                hover_time += 1
                # رسم الدائرة التي تكبر
                radius = min(hover_time * 3, 50)
                cv2.circle(img, (int(idx_tip.x * img_w), int(idx_tip.y * img_h)), radius, (0, 255, 0), 2)
                
                if hover_time >= DWELL_THRESHOLD:
                    pyautogui.click()
                    hover_time = 0 # إعادة الضبط بعد الضغط
            else:
                hover_time = 0 # إعادة الضبط إذا تحركت اليد
            
            # 3. فتح الكيبورد
            if math.hypot(idx_tip.x - pinky_tip.x, idx_tip.y - pinky_tip.y) < 0.05:
                os.system("onboard &")
                pyautogui.sleep(1)

            prev_x, prev_y = smooth_x, smooth_y
            mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)
            
    cv2.imshow("Kese7 Pro System", img)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()