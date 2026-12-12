# 🛰️ CanSat Telemetry Dashboard Prototypes (`اینده`)

[فارسی](#-توضیحات-فارسی) | [English](#-english-description)

---

## 📌 توضیحات فارسی

پروتوتایپ‌های رابط گرافیکی ایستگاه زمینی برای پروژه ماهواره‌بر دانش‌آموزی (**CanSat - ENTA Team SAT2 CMCP**) شامل نمایش موقعیت GPS، نمودار سه‌بعدی مسیر حرکت و پایش داده‌های سنسور.

### فایل‌ها
- `r.py` / `rabt2.py`: داشبورد تمام‌صفحه `Tkinter` با نمودار سه‌بعدی `Matplotlib` (`TkAgg`).
- `rabt.py`: داشبورد نمایش مختصات جغرافیایی (Latitude/Longitude)، نمودارها و تصویر پس‌زمینه.
- `سنجشی.pdf` و ویدیوی `.mp4` به دلیل حجم بالا در `.gitignore` قرار گرفته‌اند.

### پیش‌نیازها
```bash
pip install matplotlib numpy pillow
```

---

## 📌 English Description

Ground-station GUI prototypes for the **CanSat (ENTA Team SAT2 - CMCP)** aerospace competition, displaying simulated GPS coordinates, 3D trajectory plots, and telemetry panels.

### Files
- `r.py` / `rabt2.py`: Fullscreen `Tkinter` telemetry dashboard with embedded 3D `Matplotlib` plots.
- `rabt.py`: Telemetry UI showing live-updating latitude/longitude, plots, and image overlays.
- Large media/PDF reference files are excluded via `.gitignore`.

### Requirements
```bash
pip install matplotlib numpy pillow
```
