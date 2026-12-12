# 🔌 Arduino Sensor Logger & Live GUI (`proj`)

[فارسی](#-توضیحات-فارسی) | [English](#-english-description)

---

## 📌 توضیحات فارسی

پروژه دریافت لحظه‌ای داده‌های سنسور (پتانسیومتر / آردوینو) از طریق پورت سریال (`Serial`)، نمایش گرافیکی زنده در `Tkinter + Matplotlib`، ذخیره‌سازی در `MySQL` و خروجی گرفتن در فرمت‌های `Excel` و `JSON`.

### فایل‌ها
- `ARDO1.py`: رابط کاربری کامل برای خواندن داده سریال، رسم نمودار زنده، ذخیره در دیتابیس MySQL و فایل اکسل.
- `ardo_potansiometr.py`: نسخه اختصاصی خواندن مقدار پتانسیومتر از آردوینو و ثبت با برچسب زمانی.
- `sensor_data.json` / `sensor_data.xlsx` / `sensor_data_chart.svg`: نمونه خروجی‌های ثبت‌شده.

### پیش‌نیازها
```bash
pip install pyserial matplotlib numpy openpyxl mysql-connector-python
```

---

## 📌 English Description

Real-time Arduino sensor (potentiometer) telemetry project featuring a `Tkinter + Matplotlib` live dashboard, `Serial` communication, `MySQL` database logging, and `Excel`/`JSON` export.

### Files
- `ARDO1.py`: Full GUI application for live serial plotting, MySQL persistence, and Excel export.
- `ardo_potansiometr.py`: Potentiometer telemetry logger with timestamped records.
- `sensor_data.json` / `sensor_data.xlsx` / `sensor_data_chart.svg`: Sample exported data and SVG chart.

### Requirements
```bash
pip install pyserial matplotlib numpy openpyxl mysql-connector-python
```
