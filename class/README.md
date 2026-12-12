# 🧱 OOP & Image Processing (`class`)

[فارسی](#-توضیحات-فارسی) | [English](#-english-description)

---

## 📌 توضیحات فارسی

این بخش شامل تمرین‌های برنامه‌نویسی شیءگرا (OOP) در پایتون و تمرین‌های درس پردازش تصویر و یادگیری ماشین با `OpenCV` و `scikit-learn` است.

### فایل‌ها
- `oop.py`: تعریف کلاس پایه `Device` (با شمارنده نمونه‌ها) و ارث‌بری در کلاس `Tv`.
- `ersbari.py`: تمرین ارث‌بری (Inheritance) بین کلاس‌های `Computer` و `Laptop`.
- `پردازش تصویر/`:
  - `open_cv.py`: خواندن تصویر، برش ناحیه (ROI)، استخراج کانال آبی و ذخیره با `cv2`.
  - `video.py`: دریافت تصویر زنده از وب‌کم با `cv2.VideoCapture`.
  - `dataset.py`: آموزش مدل `KNeighborsClassifier` روی دیتاست `iris`.
  - `knn.py` / `knn1.py`: استخراج ویژگی از تصاویر، آموزش دسته‌بند KNN و پیش‌بینی برچسب تصویر جدید (فایل‌های دیتاست و مدل‌های حجیم در `.gitignore` هستند).

### پیش‌نیازها
```bash
pip install opencv-python scikit-learn numpy joblib
```

---

## 📌 English Description

This section covers Object-Oriented Programming (OOP) exercises in Python along with Computer Vision & Machine Learning coursework using `OpenCV` and `scikit-learn`.

### Files
- `oop.py`: Base `Device` class with instance counting and `Tv` subclass.
- `ersbari.py`: Inheritance example with `Computer` and `Laptop` classes.
- `پردازش تصویر/` (Image Processing):
  - `open_cv.py`: Image reading, ROI cropping, channel extraction, and PNG conversion.
  - `video.py`: Live webcam capture using `cv2.VideoCapture`.
  - `dataset.py`: `KNeighborsClassifier` training and evaluation on the Iris dataset.
  - `knn.py` / `knn1.py`: Image feature extraction, KNN training, and inference (datasets and large model binaries are excluded via `.gitignore`).

### Requirements
```bash
pip install opencv-python scikit-learn numpy joblib
```
