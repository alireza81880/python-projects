# 📋 Student Attendance System (`سیستم حضور غیاب`)

[فارسی](#-توضیحات-فارسی) | [English](#-english-description)

---

## 📌 توضیحات فارسی

سیستم مدیریت حضور و غیاب و ثبت نمره دانش‌آموزان با فریم‌ورک `Flask`، پایگاه‌داده `SQLAlchemy (SQLite)` و پشتیبانی از تقویم شمسی (`jdatetime`).

### ساختار و فایل‌ها
- `app.py`: نسخه اصلی برنامه Flask با مدل دیتابیس `Presence`، پنل مدیریت و تاریخ شمسی.
- `requirements.txt`: لیست وابستگی‌های پروژه (`Flask`، `Flask-SQLAlchemy`، `jdatetime`).
- `1.json`: داده‌های نمونه دانش‌آموزان.
- `system/`: نسخه ساختاریافته‌تر با تفکیک `models.py` (`Teacher` و `StudentAttendance`)، `appt.py` و پوشه `templates/`.
- `سیستم حضور غیاب/`: نسخه‌های آزمایشی و اولیه (`app.py` و `app2.py`).

### اجرا
```bash
pip install -r requirements.txt
python app.py
```

---

## 📌 English Description

Web-based student attendance and exam score management system built with `Flask`, `Flask-SQLAlchemy` (`SQLite`), and Persian Jalali calendar support (`jdatetime`).

### Structure & Files
- `app.py`: Main Flask application with `Presence` database model and Jalali date handling.
- `requirements.txt`: Project dependencies (`Flask`, `Flask-SQLAlchemy`, `jdatetime`).
- `1.json`: Sample student records.
- `system/`: Modularized version separating `models.py` (`Teacher`, `StudentAttendance`), `appt.py`, and `templates/`.
- `سیستم حضور غیاب/`: Earlier prototypes (`app.py`, `app2.py`).

### Run
```bash
pip install -r requirements.txt
python app.py
```
