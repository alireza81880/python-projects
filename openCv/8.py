import serial
import base64
import numpy as np
from PIL import Image

ser = serial.Serial('COM3', 921600, timeout=2)
WIDTH, HEIGHT = 160, 120  # مطابق رزولوشن QQVGA در کد ESP32
shape = "UNKNOWN"
image_data = bytearray()

while True:
    try:
        line = ser.readline().decode().strip()
        
        if line.startswith("SHAPE:"):
            # استخراج نوع شکل
            shape = line.split(":")[1].split("|")[0]
            print(f"Shape detected: {shape}")
            
        elif line.startswith("DATA:"):
            # دریافت و decode داده تصویر
            encoded_data = line.split(":")[1]
            decoded_data = base64.b64decode(encoded_data)
            image_data.extend(decoded_data)
            
            # اگر داده کامل دریافت شد
            if len(image_data) >= WIDTH * HEIGHT:
                # تبدیل به تصویر Grayscale
                img = Image.frombytes('L', (WIDTH, HEIGHT), image_data[:WIDTH*HEIGHT])
                img.save("output.jpg")
                print(f"Image saved! Shape: {shape}")
                image_data.clear()
                
    except KeyboardInterrupt:
        ser.close()
        break