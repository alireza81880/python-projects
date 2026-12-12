import threading
import time
import serial
from flask import Flask, render_template
from flask_socketio import SocketIO
import re
# تنظیمات سریال
SERIAL_PORT = "COM7"     # پورت آردوینو
BAUD_RATE = 9600         # سرعت ارتباط سریال

# تنظیم Flask و Socket.IO
app = Flask(__name__)
# تغییر ایجاد شده:
socketio = SocketIO(app, cors_allowed_origins="*")

latest_distance = 0

@app.route("/")
def index():
    return render_template("index.html")


# اصلاح تابع serial_reader:

# ...

def serial_reader():
    global latest_distance
    while True:
        try:
            ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
            print(f"[Serial] Port {SERIAL_PORT} opened successfully.")
            while True:
                try:
                    line = ser.readline().decode("utf-8", errors="ignore").strip()
                    print(f"[Data] Received: {line}")

                    match = re.search(r'angle:(-?\d+),distance:(\d+(\.\d+)?)', line)
                    if match:
                        angle = int(match.group(1))
                        distance = float(match.group(2))
                        
                        if 0 <= distance <= 200 and 0 <= angle <= 180:
                            latest_distance = distance
                            socketio.emit("radar_data", {"angle": angle, "distance": distance})
                except Exception as e:
                    print(f"[Serial] Read error: {e}")
                    break
        except serial.SerialException as se:
            print(f"[Serial] Port error: {se}. Retrying in 5 seconds...")
            time.sleep(5)


if __name__ == "__main__":
    threading.Thread(target=serial_reader, daemon=True).start()
    print("[Main] Serial thread started.")
    socketio.run(app, host="0.0.0.0", port=5000)
