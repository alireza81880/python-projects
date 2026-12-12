# 🔌 Reading Serial Data from USB (`Reading from USB`)

[فارسی](#-توضیحات-فارسی) | [English](#-english-description)

---

## 📌 توضیحات فارسی

تمرین‌های خواندن داده از پورت USB/Serial و نمایش نمودار زنده (Real-Time) در `Matplotlib` و ادغام آن با رابط گرافیکی `Tkinter` (`FigureCanvasTkAgg` و `PanedWindow`).

### فایل‌ها
- `1.PY`: خواندن پیوسته داده از پورت `COM6` با `pyserial` و انیمیشن نمودار.
- `2.py`: ادغام نمودار زنده `Matplotlib` در پنجره `Tkinter`.
- `3.py`: تمرین چیدمان پنل‌های تو در تو با `PanedWindow` در `Tkinter`.
- `figure_to_tk`: نمونه کد اتصال نمودار به Tkinter.

### پیش‌نیازها
```bash
pip install pyserial matplotlib numpy
```

---

## 📌 English Description

Exercises for reading data from a USB/Serial port and rendering real-time `Matplotlib` animations embedded inside `Tkinter` (`FigureCanvasTkAgg` and `PanedWindow`).

### Files
- `1.PY`: Continuous serial reader (`COM6`) with `FuncAnimation`.
- `2.py`: Embedding a real-time `Matplotlib` plot inside `Tkinter`.
- `3.py`: Nested `PanedWindow` layout experiment in `Tkinter`.
- `figure_to_tk`: Reference snippet for embedding figures in Tkinter.

### Requirements
```bash
pip install pyserial matplotlib numpy
```
