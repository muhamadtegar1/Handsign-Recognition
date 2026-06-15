import cv2
import math
import time
import os
import numpy as np
from ultralytics import YOLO
import cvzone

# --- KONFIGURASI ---
CONFIDENCE_THRESHOLD = 0.5
MODEL_PATH = 'best.pt'
TIMER_THRESHOLD = 1.5      
COOLDOWN_TIME = 2.0        
MAX_TEXT_LENGTH = 30        

# Setup Folder Screenshot
if not os.path.exists("screenshots"):
    os.makedirs("screenshots")

# Inisialisasi
cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)

print("Sedang memuat model...")
model = YOLO(MODEL_PATH)

classNames = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
              'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

# Variabel Logika
current_word = ""        
last_char_detected = "" 
timer_start = 0          
last_typed_time = 0      

print("------------------------------------------------")
print("SISTEM WORD CONSTRUCTION SIAP!")
print("Screenshot OTOMATIS mencakup seluruh UI & Teks.")
print("------------------------------------------------")

while True:
    success, img = cap.read()
    if not success: break
    
    img = cv2.flip(img, 1) # Mirror

    results = model(img, stream=True, verbose=False)
    
    hand_detected = False
    detected_char_now = None
    
    # Variabel penanda untuk screenshot frame ini
    pending_screenshot_name = None 

    # Cek status Cooldown
    current_time = time.time()
    is_cooldown = (current_time - last_typed_time) < COOLDOWN_TIME

    # --- 1. PROSES DETEKSI ---
    for r in results:
        boxes = r.boxes
        for box in boxes:
            conf = math.ceil((box.conf[0] * 100)) / 100
            
            if conf > CONFIDENCE_THRESHOLD:
                hand_detected = True
                
                x1, y1, x2, y2 = box.xyxy[0]
                x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                w, h = x2 - x1, y2 - y1
                
                cls = int(box.cls[0])
                currentClass = classNames[cls]
                detected_char_now = currentClass

                # Visualisasi Kotak
                box_color = (100, 100, 100) if is_cooldown else (255, 0, 255)
                cvzone.cornerRect(img, (x1, y1, w, h), colorR=box_color)
                
                status_text = f'{currentClass} (WAIT)' if is_cooldown else f'{currentClass} {int(conf*100)}%'
                cvzone.putTextRect(img, status_text, (max(0, x1), max(35, y1)), 
                                   scale=2, thickness=2, offset=5,
                                   colorR=box_color)

    # --- 2. LOGIKA PENGUNCI (TIMER) ---
    if hand_detected and detected_char_now and not is_cooldown:
        if detected_char_now == last_char_detected:
            elapsed_time = current_time - timer_start
            
            # Loading Bar
            bar_width = int((elapsed_time / TIMER_THRESHOLD) * 200)
            bar_width = min(200, bar_width)
            
            cv2.rectangle(img, (x1, y1 - 40), (x1 + 200, y1 - 20), (200, 200, 200), -1)
            cv2.rectangle(img, (x1, y1 - 40), (x1 + bar_width, y1 - 20), (0, 255, 0), -1)
            
            if elapsed_time > TIMER_THRESHOLD:
                current_word += detected_char_now
                print(f"👉 Mengetik: {detected_char_now}")
                
                # --- SIAPKAN SCREENSHOT (Jangan simpan dulu, tandai saja) ---
                ts = int(time.time())
                pending_screenshot_name = f'screenshots/{detected_char_now}_{ts}.jpg'
                
                # Set Cooldown
                last_typed_time = time.time() 
                timer_start = time.time()
                
                # Flash Hijau
                cv2.rectangle(img, (0,0), (1280, 720), (0, 255, 0), 10) 

        else:
            last_char_detected = detected_char_now
            timer_start = time.time()
            
    elif is_cooldown:
        timer_start = time.time() 

    # --- 3. UI & TEXT SCROLLING (GAMBAR DULU BARU FOTO) ---
    cv2.rectangle(img, (50, 600), (1230, 700), (240, 240, 240), -1)
    cv2.rectangle(img, (50, 600), (1230, 700), (50, 50, 50), 3)

    display_text = current_word
    if len(current_word) > MAX_TEXT_LENGTH:
        display_text = "..." + current_word[-(MAX_TEXT_LENGTH):] 

    cv2.putText(img, display_text, (70, 670), cv2.FONT_HERSHEY_SIMPLEX, 
                2, (0, 0, 0), 3)

    info_color = (100, 100, 255) if is_cooldown else (100, 255, 100)
    status_msg = "MODE: COOLDOWN" if is_cooldown else "MODE: READY"
    cv2.putText(img, status_msg, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, info_color, 2)
    
    cv2.putText(img, "[Spasi]: Space | [Del/C]: Clear All | [Backspace]: Hapus 1", (50, 590), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (50, 50, 50), 2)

    # --- 4. EKSEKUSI SCREENSHOT DI SINI (SETELAH SEMUA DIGAMBAR) ---
    if pending_screenshot_name is not None:
        cv2.imwrite(pending_screenshot_name, img)
        print(f"📸 Full UI Screenshot Tersimpan: {pending_screenshot_name}")

    cv2.imshow("BISINDO Translator V2.2 (Full Screenshot)", img)

    # --- 5. KONTROL KEYBOARD ---
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord('q'): 
        break
    elif key == 8: 
        current_word = current_word[:-1]
    elif key == 32: 
        current_word += " "
        print("👉 [SPASI MANUAL]")
    elif key == 127 or key == ord('c'): 
        current_word = ""
        print("👉 [CLEAR ALL]")

cap.release()
cv2.destroyAllWindows()