import cv2
import numpy as np
import mysql.connector
import os
from datetime import datetime, timedelta
from skimage.metrics import structural_similarity as ssim
from openpyxl import Workbook, load_workbook
from openpyxl.styles import numbers
import threading

# اتصال به پایگاه داده MySQL
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="face_database"
)
mycursor = mydb.cursor()

# ایجاد جدول (اگر قبلاً وجود ندارد)
mycursor.execute("""
CREATE TABLE IF NOT EXISTS faces (
    id INT AUTO_INCREMENT PRIMARY KEY,
    image_hash VARCHAR(255) NOT NULL UNIQUE,
    image_data LONGBLOB NOT NULL,
    timestamp DATETIME NOT NULL
)
""")

# تابع برای محاسبه Hash تصویر
def calculate_image_hash(image):
    try:
        # محاسبه MD5 Hash تصویر
        hash_object = hashlib.md5(image.tobytes()) # type: ignore
        return hash_object.hexdigest()
    except Exception as e:
        print(f"Error calculating image hash: {e}")
        return None

# تابع برای چک کردن مشابه‌سازی تصویر
def is_duplicate_image(new_image):
    try:
        # خواندن تمام تصاویر موجود در پایگاه داده
        mycursor.execute("SELECT image_data FROM faces")
        results = mycursor.fetchall()

        for row in results:
            stored_image_binary = row[0]
            stored_image = cv2.imdecode(np.frombuffer(stored_image_binary, dtype=np.uint8), cv2.IMREAD_COLOR)

            # مقایسه تصویر جدید با تصویر ذخیره‌شده
            if compare_images(new_image, stored_image):
                print("Duplicate image detected.")
                return True

        return False
    except Exception as e:
        print(f"Error checking duplicate image: {e}")
        return False

# تابع برای مقایسه دو تصویر با SSIM
def compare_images(imageA, imageB):
    try:
        # تبدیل تصاویر به سیاه‌وسفید
        grayA = cv2.cvtColor(imageA, cv2.COLOR_BGR2GRAY)
        grayB = cv2.cvtColor(imageB, cv2.COLOR_BGR2GRAY)

        # تنظیم اندازه تصاویر به یکسان
        if grayA.shape != grayB.shape:
            grayB = cv2.resize(grayB, grayA.shape[::-1])

        # محاسبه SSIM
        similarity_score = ssim(grayA, grayB)

        # اگر شباهت بیشتر از 90% باشد، تصویر تکراری است
        return similarity_score > 0.9
    except Exception as e:
        print(f"Error comparing images: {e}")
        return False

# تابع برای ذخیره تصویر در پایگاه داده
def save_image_to_database(image, timestamp):
    try:
        # محاسبه Hash تصویر
        image_hash = calculate_image_hash(image)

        if image_hash is None:
            return

        # چک کردن وجود عکس در پایگاه داده
        mycursor.execute("SELECT id FROM faces WHERE image_hash = %s", (image_hash,))
        result = mycursor.fetchone()

        if result:
            print("Image already exists in the database based on hash.")
            return

        # چک کردن مشابه‌سازی با تصاویر ذخیره‌شده
        if is_duplicate_image(image):
            return

        # تبدیل تصویر به قالب Binary
        _, img_encoded = cv2.imencode('.jpg', image)
        img_binary = img_encoded.tobytes()

        # ذخیره تصویر در پایگاه داده
        sql = "INSERT INTO faces (image_hash, image_data, timestamp) VALUES (%s, %s, %s)"
        val = (image_hash, img_binary, timestamp)
        mycursor.execute(sql, val)
        mydb.commit()
        print(f"Image saved to database with hash: {image_hash}")
    except mysql.connector.IntegrityError:
        print("Duplicate image detected based on hash. Skipping...")
    except Exception as e:
        print(f"Database error: {e}")

# تابع برای خواندن تصاویر از وب‌کم و تشخیص چهره
def capture_and_save_faces():
    # لود کردن Cascade Classifier برای تشخیص چهره
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    # باز کردن وب‌کم
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Cannot receive frame (stream end?). Exiting ...")
            break

        # تبدیل تصویر به سیاه‌وسفید
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # تشخیص چهره
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        # نمایش مستطیل حول چهره
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

            # جدا کردن چهره از تصویر
            face_image = frame[y:y+h, x:x+w]

            # ذخیره چهره در پایگاه داده (اگر تکراری نباشد)
            if not is_duplicate_image(face_image):
                save_image_to_database(face_image, datetime.now())

        # نمایش تصویر
        cv2.imshow('Face Detection', frame)

        # خروج با زدن کلید 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # آزاد کردن منابع
    cap.release()
    cv2.destroyAllWindows()

# شروع برنامه
if __name__ == "__main__":
    capture_and_save_faces()

