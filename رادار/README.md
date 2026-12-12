# 📡 Online Ultrasonic Radar (`رادار`)

[فارسی](#-توضیحات-فارسی) | [English](#-english-description)

---

## 📌 توضیحات فارسی

سیستم رادار آنلاین تحت وب با استفاده از `Flask` و `Flask-SocketIO` که داده‌های فاصله و زاویه را از آردوینو (پورت سریال `COM7`) دریافت کرده و به صورت لحظه‌ای (Real-Time) در صفحه وب نمایش می‌دهد.

### فایل‌ها
- `app.py`: سرور `Flask + SocketIO` و ترد خواندن پورت سریال از آردوینو.
- `templates/index.html`: رابط کاربری رادار فارسی (RTL) با انیمیشن اسکن و نمایش فاصله.

### اجرا
```bash
pip install flask flask-socketio pyserial
python app.py
```

---

## 📌 English Description

Real-time web-based ultrasonic radar built with `Flask` and `Flask-SocketIO`, streaming distance/angle readings from an Arduino over `Serial` (`COM7`) to a live browser UI.

### Files
- `app.py`: `Flask + SocketIO` backend with a background serial reader thread.
- `templates/index.html`: RTL Persian radar visualization frontend.

### Run
```bash
pip install flask flask-socketio pyserial
python app.py
```
