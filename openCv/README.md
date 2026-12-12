# 👁️ OpenCV & Serial Vision (`openCv`)

[فارسی](#-توضیحات-فارسی) | [English](#-english-description)

---

## 📌 توضیحات فارسی

مجموعه‌ای از تمرین‌های پردازش تصویر با `OpenCV`، ثبت تصویر در دیتابیس `MySQL` و دریافت فریم‌های تصویری از طریق پورت سریال (`ESP32`).

### فایل‌ها
- `1.py` تا `6.py`: آموزش‌های پایه OpenCV شامل خواندن و نمایش تصویر، برش (ROI)، ترکیب دو تصویر و عملیات ماتریسی.
- `7.py`: تشخیص چهره/تصویر با `OpenCV` و محاسبه شباهت (`SSIM`)، ثبت داده‌ها در `MySQL` و خروجی `Excel` با `openpyxl` و `threading`.
- `8.py`: دریافت تصویر و تشخیص شکل (`SHAPE`) از میکروکنترلر ESP32 از طریق پورت سریال (`COM3` با نرخ `921600`) و بازسازی تصویر با `Pillow`.

### پیش‌نیازها
```bash
pip install opencv-python numpy pillow pyserial scikit-image openpyxl mysql-connector-python
```

---

## 📌 English Description

A collection of `OpenCV` image processing scripts, MySQL + Excel logging, and serial image streaming from an ESP32 microcontroller.

### Files
- `1.py` – `6.py`: Core OpenCV exercises (reading/displaying images, ROI slicing, image addition/blending).
- `7.py`: Vision script combining OpenCV, `SSIM` similarity comparison, `MySQL` storage, and `openpyxl` Excel export with threading.
- `8.py`: Reads shape metadata and raw QQVGA image frames from ESP32 over `Serial` (`COM3`, `921600` baud) and reconstructs images using `Pillow`.

### Requirements
```bash
pip install opencv-python numpy pillow pyserial scikit-image openpyxl mysql-connector-python
```
