# 🐍 Python Projects & Experiments Collection

> مجموعه‌ای جامع از پروژه‌ها، تمرین‌ها و آزمایش‌های پایتون در حوزه‌های وب، رابط گرافیکی (Tkinter)، پردازش تصویر، ارتباط سریال/آردوینو، پایگاه‌داده و مصورسازی داده.
>
> A comprehensive collection of Python projects, coursework, and experiments spanning Web (Flask/Streamlit), Desktop GUIs (Tkinter), Computer Vision (OpenCV/ML), IoT/Arduino Serial Telemetry, Databases (MySQL/SQLite), and Data Visualization.

[🇮🇷 راهنمای فارسی](#-بخشهای-ریپازیتوری-فارسی) • [🇬🇧 English Guide](#-repository-sections-english)

---

## 🇮🇷 بخش‌های ریپازیتوری (فارسی)

هر پوشه در این ریپازیتوری مربوط به یک موضوع یا پروژه مستقل است و دارای یک فایل `README.md` اختصاصی با توضیحات دقیق‌تر می‌باشد:

### 🌐 وب، شبکه و ربات‌ها (Web, Networking & Bots)
| پوشه | توضیحات |
| :--- | :--- |
| [سیستم حضور غیاب](./سیستم%20حضور%20غیاب/README.md) | سیستم حضور و غیاب و ثبت نمرات با `Flask`، `SQLAlchemy` و تقویم شمسی (`jdatetime`) |
| [رادار](./رادار/README.md) | رادار آنلاین تحت وب با `Flask-SocketIO` و دریافت لحظه‌ای فاصله از آردوینو |
| [chat](./chat/README.md) | چت تحت شبکه با `Socket` و `Threading` (نسخه ترمینال + نسخه گرافیکی Tkinter) |
| [bot_in_python](./bot_in_python/README.md) | ربات تلگرام با `pyTelegramBotAPI` و SQLite + نمونه Cloudflare Worker |

### 🛰️ سخت‌افزار، آردوینو و ایستگاه زمینی (IoT, Arduino & Telemetry)
| پوشه | توضیحات |
| :--- | :--- |
| [project](./project/README.md) | ایستگاه زمینی تله‌متری و استریم ESP32 (`رابط`)، گزارش‌سازی خودکار (`system_gozaresh`) و تبدیل متن به اکسل (`excel_file`) |
| [اینده](./اینده/README.md) | پروتوتایپ‌های داشبورد ایستگاه زمینی **CanSat (ENTA Team SAT2)** با نمودار سه‌بعدی |
| [proj](./proj/README.md) | دریافت داده از پتانسیومتر آردوینو، نمایش زنده در Tkinter، ذخیره در MySQL و خروجی Excel/JSON |
| [Reading from USB](./Reading%20from%20USB/README.md) | خواندن داده از پورت USB/Serial و رسم نمودار زنده در `Matplotlib` و `Tkinter` |

### 🖥️ رابط گرافیکی و پردازش تصویر (GUI & Computer Vision)
| پوشه | توضیحات |
| :--- | :--- |
| [tkinter](./tkinter/README.md) | آموزش گام‌به‌گام ویجت‌های `Tkinter` و ادغام نمودارهای `Matplotlib` |
| [openCv](./openCv/README.md) | پردازش تصویر با `OpenCV`، محاسبه شباهت `SSIM`، ثبت در MySQL و دریافت تصویر سریال از ESP32 |
| [class](./class/README.md) | تمرین‌های شیءگرایی (OOP) و پردازش تصویر / دسته‌بندی با `KNN` و `scikit-learn` |

### 📊 داده، پایگاه‌داده و ابزارها (Data, Databases & Utilities)
| پوشه | توضیحات |
| :--- | :--- |
| [plot](./plot/README.md) | انواع نمودارهای دو بعدی و سه‌بعدی با `Matplotlib`، `Seaborn` و `Pandas` |
| [pygal](./pygal/README.md) | تولید نمودارهای برداری `SVG` با کتابخانه `Pygal` |
| [sqlll.python](./sqlll.python/README.md) | اتصال به `MySQL`، رسم نمودار زمان‌دار از دیتابیس و تبدیل اکسل به `JSON` |
| [tabdilat](./tabdilat/README.md) | تبدیل فایل اکسل (`.xlsx`) به فایل متنی با جداکننده Tab |
| [compiler](./compiler/README.md) | تمرین‌های درس کامپایلر: ماشین حالت متناهی (DFA) و تحلیل‌گر لغوی |
| [viros.py](./viros.py/README.md) | آزمایش‌های آموزشی کار با رجیستری ویندوز (`winreg`) و فایل‌سیستم |

---

## 🇬🇧 Repository Sections (English)

Each directory represents a standalone topic or project and includes its own dedicated `README.md`:

### 🌐 Web, Networking & Bots
- **[`سیستم حضور غیاب`](./سیستم%20حضور%20غیاب/README.md)** — Student attendance & grading web app using `Flask`, `SQLAlchemy`, and Jalali dates (`jdatetime`).
- **[`رادار`](./رادار/README.md)** — Real-time ultrasonic radar web dashboard powered by `Flask-SocketIO` and Arduino serial input.
- **[`chat`](./chat/README.md)** — Multi-threaded TCP socket chat applications (both CLI and Telegram-styled `Tkinter` GUI).
- **[`bot_in_python`](./bot_in_python/README.md)** — Telegram bot built with `pyTelegramBotAPI` + SQLite, plus a Cloudflare Worker handler.

### 🛰️ IoT, Arduino & Telemetry
- **[`project`](./project/README.md)** — CanSat/ESP32 ground-station GUI & 3D trajectory plots, automated Excel reporting, and Streamlit/Tkinter text-to-Excel tools.
- **[`اینده`](./اینده/README.md)** — CanSat (`ENTA Team SAT2 - CMCP`) telemetry dashboard prototypes.
- **[`proj`](./proj/README.md)** — Arduino potentiometer serial logger with live `Tkinter` plotting, `MySQL` storage, and `Excel`/`JSON` export.
- **[`Reading from USB`](./Reading%20from%20USB/README.md)** — Real-time USB/Serial plotting embedded into `Tkinter`.

### 🖥️ Desktop GUI & Computer Vision
- **[`tkinter`](./tkinter/README.md)** — Complete `Tkinter` widget tutorials and `Matplotlib` integration examples.
- **[`openCv`](./openCv/README.md)** — `OpenCV` image manipulation, `SSIM` face comparison, `MySQL` logging, and `ESP32` serial image reconstruction.
- **[`class`](./class/README.md)** — Python OOP exercises and `OpenCV` / `scikit-learn` KNN image classification.

### 📊 Data, Databases & Utilities
- **[`plot`](./plot/README.md)** — 2D/3D visualizations with `Matplotlib`, `Seaborn`, and `Pandas`.
- **[`pygal`](./pygal/README.md)** — Interactive `SVG` bar chart generation with `Pygal`.
- **[`sqlll.python`](./sqlll.python/README.md)** — `MySQL` real-time sensor logging, live plotting, and Excel-to-JSON conversion.
- **[`tabdilat`](./tabdilat/README.md)** — Excel (`.xlsx`) to tab-delimited text converter.
- **[`compiler`](./compiler/README.md)** — Compiler design DFA & lexical analyzer exercises (`Python` & `C`).
- **[`viros.py`](./viros.py/README.md)** — Educational Windows Registry (`winreg`) and batch file experiments.

---

## ⚙️ نکات راه‌اندازی و امنیت / Setup & Security Notes

- **محیط‌های مجازی و فایل‌های حجیم (Virtualenvs & Large Files):** پوشه‌های `venv`/`.venv`، `__pycache__`، فایل‌های `.exe`، `.mp4`، `.pdf`، دیتاست‌های تصویری و مدل‌های حجیم از طریق `.gitignore` از مخزن حذف شده‌اند تا ریپازیتوری سبک بماند.
- **امنیت و توکن‌ها (Secrets):** توکن‌های ربات و رمزهای دیتابیس در کدها با مقدارهای نمونه جایگزین شده‌اند. برای اجرای `bot_in_python` از متغیر محیطی `BOT_TOKEN` یا فایل `config.example.py` استفاده کنید.
