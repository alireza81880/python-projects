import random
import tkinter as tk
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import numpy as np
import cv2
from PIL import Image, ImageTk

# تنظیمات پنجره اصلی
rt = tk.Tk()
rt.title("ENTA Team SAT2 - CMCP")
rt.geometry("1600x1000")
rt.configure(bg="#f0f0f0")  # رنگ پس‌زمینه پنجره

# ایجاد منو
menu_bar = tk.Menu(rt)

# منوی فایل
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Exit", command=rt.quit)  # گزینه خروج
menu_bar.add_cascade(label="File", menu=file_menu)

rt.config(menu=menu_bar)

# ایجاد قاب برای اطلاعات
frm_info = tk.Frame(rt, bg="#f0f0f0")
frm_info.pack(side=tk.TOP, padx=20, pady=20)

# نمایش اطلاعات سنسور
lbl_sensor_num = tk.Label(frm_info, text="Sensor number: 2", bg="#f0f0f0", font=("Arial", 12))
lbl_sensor_num.grid(row=0, column=0, padx=10, pady=5, sticky="w")

lbl_radiation = tk.Label(frm_info, text="Radiation intensity: 1103.69 W/m²", bg="#f0f0f0", font=("Arial", 12))
lbl_radiation.grid(row=1, column=0, padx=10, pady=5, sticky="w")

lbl_battery = tk.Label(frm_info, text="Battery voltage: 7.4 V", bg="#f0f0f0", font=("Arial", 12))
lbl_battery.grid(row=2, column=0, padx=10, pady=5, sticky="w")

lbl_autonomy = tk.Label(frm_info, text="Autonomy: 100%", bg="#f0f0f0", font=("Arial", 12))
lbl_autonomy.grid(row=3, column=0, padx=10, pady=5, sticky="w")

# نمایش اطلاعات جی‌پی‌اس
lbl_gps = tk.Label(frm_info, text="GPS Coordinates:", bg="#f0f0f0", font=("Arial", 12))
lbl_gps.grid(row=0, column=1, padx=10, pady=5, sticky="w")

lbl_latitude = tk.Label(frm_info, text="Latitude: 5.6.97443008 decimal degrees", bg="#f0f0f0", font=("Arial", 12))
lbl_latitude.grid(row=1, column=1, padx=10, pady=5, sticky="w")

lbl_longitude = tk.Label(frm_info, text="Longitude: 25.15649032 decimal degrees", bg="#f0f0f0", font=("Arial", 12))
lbl_longitude.grid(row=2, column=1, padx=10, pady=5, sticky="w")

# ایجاد قاب برای بخش لایو و نمودارها
frm_main = tk.Frame(rt, bg="#f0f0f0")
frm_main.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

# بخش لایو (دوربین لپ‌تاپ)
frm_live = tk.Frame(frm_main, bg="#f0f0f0")
frm_live.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

lbl_live = tk.Label(frm_live, text="Live Camera Feed", bg="#f0f0f0", font=("Arial", 12))
lbl_live.pack()

# ایجاد برچسب برای نمایش تصویر دوربین
lbl_camera = tk.Label(frm_live, bg="#f0f0f0")
lbl_camera.pack()

# تابع به‌روزرسانی تصویر دوربین
def update_camera():
    ret, frame = cap.read()
    if ret:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame)
        imgtk = ImageTk.PhotoImage(image=img)
        lbl_camera.imgtk = imgtk
        lbl_camera.configure(image=imgtk)
    lbl_camera.after(10, update_camera)

# باز کردن دوربین
cap = cv2.VideoCapture(0)

# شروع به‌روزرسانی تصویر دوربین
update_camera()

# ایجاد نمودارها با استفاده از Matplotlib
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(8, 10), facecolor="#f0f0f0")

# نمودار دما
temp_data = []
temp_line, = ax1.plot([], [], lw=2, color='red')
ax1.set_title("Temperature over time", color="#333333")
ax1.set_xlabel("Time", color="#333333")
ax1.set_ylabel("Temperature (°C)", color="#333333")
ax1.set_xlim(0, 10)
ax1.set_ylim(0, 50)
ax1.tick_params(colors="#333333")

# نمودار فشار
pressure_data = []
pressure_line, = ax2.plot([], [], lw=2, color='blue')
ax2.set_title("Pressure over time", color="#333333")
ax2.set_xlabel("Time", color="#333333")
ax2.set_ylabel("Pressure (hPa)", color="#333333")
ax2.set_xlim(0, 10)
ax2.set_ylim(900, 1100)
ax2.tick_params(colors="#333333")

# نمودار ارتفاع
altitude_data = []
altitude_line, = ax3.plot([], [], lw=2, color='green')
ax3.set_title("Altitude over time", color="#333333")
ax3.set_xlabel("Time", color="#333333")
ax3.set_ylabel("Altitude (m)", color="#333333")
ax3.set_xlim(0, 10)
ax3.set_ylim(0, 100)
ax3.tick_params(colors="#333333")

# ایجاد Canvas برای نمودارها
canvas = FigureCanvasTkAgg(fig, master=frm_main)
canvas.draw()
canvas.get_tk_widget().grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

# متغیرهای جهانی
scat = None

def update_plots():
    global temp_data, pressure_data, altitude_data

    try:
        if not rt.winfo_exists():  # بررسی باز بودن پنجره
            return

        # تولید داده‌های تصادفی برای نمایش در نمودارها
        temp_data.append(random.uniform(20, 30))
        pressure_data.append(random.uniform(1000, 1020))
        altitude_data.append(random.uniform(0, 100))

        # به‌روزرسانی نمودارها
        temp_line.set_data(range(len(temp_data)), temp_data)
        pressure_line.set_data(range(len(pressure_data)), pressure_data)
        altitude_line.set_data(range(len(altitude_data)), altitude_data)

        ax1.set_xlim(0, len(temp_data))
        ax2.set_xlim(0, len(pressure_data))
        ax3.set_xlim(0, len(altitude_data))

        canvas.draw()
        rt.after(500, update_plots)  # به‌روزرسانی هر 500 میلی‌ثانیه
    except Exception as e:
        print(f"An error occurred: {e}")

# شروع به‌روزرسانی نمودارها
update_plots()

# تنظیم وزن سطرها و ستون‌ها برای چیدمان بهتر
frm_main.grid_rowconfigure(0, weight=1)
frm_main.grid_columnconfigure(0, weight=1)
frm_main.grid_columnconfigure(1, weight=1)

# شروع حلقه اصلی رویداد
rt.mainloop()

# آزاد کردن دوربین پس از بسته شدن پنجره
cap.release()