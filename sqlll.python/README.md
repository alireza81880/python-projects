# 🗄️ MySQL, JSON & Sensor Persistence (`sqlll.python`)

[فارسی](#-توضیحات-فارسی) | [English](#-english-description)

---

## 📌 توضیحات فارسی

مجموعه اسکریپت‌های کار با پایگاه‌داده `MySQL`، تبدیل فرمت‌های `Excel` و `JSON`، رسم نمودار زنده از داده‌های دیتابیس و یک نمونه ابزار بررسی رمز شبکه‌های Wi-Fi در ویندوز.

### فایل‌ها
- `s.py` / `seneor.py`: اتصال به `MySQL`، ساخت جدول `real_time_data`، درج داده و رسم نمودار زمان‌دار با `Matplotlib`.
- `sql_sensor.py`: نسخه گرافیکی (`Tkinter`) برای نمایش زنده داده‌های سنسور از `MySQL`.
- `sql1.py`: تبدیل فایل اکسل (`sensor_data.xlsx`) به `JSON` با `pandas`.
- `ramz.py` / `ramz1.py`: اسکریپت‌های بررسی پروفایل‌های Wi-Fi در ویندوز با `netsh`.
- `product.json` / `sensor_data.json` / `sensor_data.xlsx`: داده‌های نمونه.

### پیش‌نیازها
```bash
pip install mysql-connector-python matplotlib pandas openpyxl numpy
```

---

## 📌 English Description

Scripts for `MySQL` database integration, `Excel` to `JSON` conversion, live database-backed `Matplotlib` plotting, and Windows Wi-Fi profile inspection utilities.

### Files
- `s.py` / `seneor.py`: Connects to `MySQL`, creates `real_time_data`, inserts records, and plots time-series data.
- `sql_sensor.py`: `Tkinter` GUI dashboard streaming live sensor values from `MySQL`.
- `sql1.py`: Converts `sensor_data.xlsx` to `sensor_data.json` using `pandas`.
- `ramz.py` / `ramz1.py`: Windows `netsh` Wi-Fi profile utilities.
- `product.json` / `sensor_data.json` / `sensor_data.xlsx`: Sample datasets.

### Requirements
```bash
pip install mysql-connector-python matplotlib pandas openpyxl numpy
```
