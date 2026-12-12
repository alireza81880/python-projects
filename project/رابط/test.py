import random
import tkinter as tk
from tkinter import ttk
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import numpy as np
import cv2
from PIL import Image, ImageTk
from datetime import datetime

# تنظیمات پنجره اصلی
rt = tk.Tk()
rt.title("ENTA Team SAT2 - CMCP")
rt.geometry("1200x800")  # اندازه بهینه‌شده
rt.configure(bg="#2E3440")

# ایجاد منو
menu_bar = tk.Menu(rt)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Exit", command=rt.quit)
menu_bar.add_cascade(label="File", menu=file_menu)
rt.config(menu=menu_bar)

# ایجاد قاب برای اطلاعات (فشرده‌تر)
frm_info = tk.Frame(rt, bg="#3B4252")
frm_info.pack(side=tk.TOP, fill=tk.X, padx=10, pady=5)

# اطلاعات سنسور و جی‌پی‌اس (فشرده‌تر)
info_text = "سنسور: ۲ | تشعشع: ۱۱۰۳.۶۹ W/m² | باتری: ۷.۴ V | خودکار: ۱۰۰٪"
gps_text = "GPS: ۵.۶.۹۷۴۴۳۰۰۸°, ۲۵.۱۵۶۴۹۰۳۲°"
tk.Label(frm_info, text=info_text, bg="#3B4252", fg="#ECEFF4", font=("Arial", 10)).pack(side=tk.TOP, padx=5)
tk.Label(frm_info, text=gps_text, bg="#3B4252", fg="#ECEFF4", font=("Arial", 10)).pack(side=tk.TOP, padx=5)

# قاب اصلی
frm_main = tk.Frame(rt, bg="#2E3440")
frm_main.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

# لوگو (سمت راست بالا)
try:
    logo = Image.open("logo.png")
    logo = logo.resize((60, 60), Image.Resampling.LANCZOS)  # کوچک‌تر کردن لوگو
    logo = ImageTk.PhotoImage(logo)
    lbl_logo = tk.Label(rt, image=logo, bg="#2E3440")  # چسباندن به پنجره اصلی
    lbl_logo.place(relx=1, rely=0, anchor="ne")  # موقعیت‌دهی مطلق
except Exception as e:
    print(f"Error loading logo: {e}")

# بخش لایو (فشرده‌تر)
frm_live = tk.Frame(frm_main, bg="#4C566A")  # رنگ متفاوت
frm_live.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
lbl_live = tk.Label(frm_live, text="Live Camera", bg="#4C566A", fg="#ECEFF4", font=("Arial", 10, "bold"))
lbl_live.pack()
lbl_camera = tk.Label(frm_live, bg="#4C566A")
lbl_camera.pack()

cap = cv2.VideoCapture(0)

def update_camera():
    try:
        ret, frame = cap.read()
        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = cv2.resize(frame, (160, 120))  # اندازه کوچک‌تر
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            lbl_camera.imgtk = imgtk
            lbl_camera.configure(image=imgtk)
        lbl_camera.after(30, update_camera)  # به‌روزرسانی سریع‌تر
    except:
        pass  # خطاها نادیده گرفته شوند

update_camera()

# بخش ساعت و تاریخ (فشرده‌تر)
lbl_datetime = tk.Label(rt, text="", bg="#2E3440", fg="#ECEFF4", font=("Arial", 10))
lbl_datetime.pack(side=tk.BOTTOM, fill=tk.X)

def update_datetime():
    now = datetime.now()
    lbl_datetime.config(text=f"{now.strftime('%Y/%m/%d - %H:%M:%S')}")
    rt.after(1000, update_datetime)

update_datetime()

# داده‌های اولیه
temp_data, humidity_data, altitude_data = [], [], []

# ایجاد نمودار دما
fig_temp, ax1 = plt.subplots(figsize=(5, 3), facecolor="#2E3440", dpi=80)
ax1.set_title("Temperature (°C)", color="#ECEFF4", fontsize=10)
ax1.tick_params(colors="#ECEFF4", labelsize=8)
ax1.spines['top'].set_visible(True)
ax1.spines['right'].set_visible(True)
ax1.spines['left'].set_color('#ECEFF4')
ax1.spines['bottom'].set_color('#ECEFF4')

# ایجاد نمودار رطوبت
fig_humidity, ax2 = plt.subplots(figsize=(5, 3), facecolor="#2E3440", dpi=80)
ax2.set_title("Humidity (%)", color="#ECEFF4", fontsize=10)
ax2.tick_params(colors="#ECEFF4", labelsize=8)
ax2.spines['top'].set_visible(True)
ax2.spines['right'].set_visible(True)
ax2.spines['left'].set_color('#ECEFF4')
ax2.spines['bottom'].set_color('#ECEFF4')

# ایجاد نمودار ارتفاع
fig_altitude, ax3 = plt.subplots(figsize=(5, 3), facecolor="#2E3440", dpi=80)
ax3.set_title("Altitude (m)", color="#ECEFF4", fontsize=10)
ax3.tick_params(colors="#ECEFF4", labelsize=8)
ax3.spines['top'].set_visible(True)
ax3.spines['right'].set_visible(True)
ax3.spines['left'].set_color('#ECEFF4')
ax3.spines['bottom'].set_color('#ECEFF4')

# ایجاد Canvas برای نمودارها
canvas_temp = FigureCanvasTkAgg(fig_temp, master=frm_main)
canvas_humidity = FigureCanvasTkAgg(fig_humidity, master=frm_main)
canvas_altitude = FigureCanvasTkAgg(fig_altitude, master=frm_main)

# چیدمان نمودارها با استفاده از grid
canvas_temp.get_tk_widget().grid(row=0, column=1, padx=10, pady=5, sticky="nsew")
canvas_humidity.get_tk_widget().grid(row=1, column=1, padx=10, pady=5, sticky="nsew")
canvas_altitude.get_tk_widget().grid(row=2, column=1, padx=10, pady=5, sticky="nsew")

def update_data():
    # تولید داده‌های تصادفی
    temp = random.uniform(15, 30)  # دما بین 15 تا 30 درجه سانتیگراد
    humidity = random.uniform(30, 100)  # رطوبت بین 30 تا 100 درصد
    altitude = random.uniform(0, 500)  # ارتفاع بین 0 تا 500 متر

    temp_data.append(temp)
    humidity_data.append(humidity)
    altitude_data.append(altitude)

    # به‌روزرسانی نمودارها
    ax1.clear()
    ax2.clear()
    ax3.clear()

    ax1.plot(temp_data, lw=1, color='red')
    ax2.plot(humidity_data, lw=1, color='green')
    ax3.plot(altitude_data, lw=1, color='blue')

    ax1.set_title("Temperature (°C)", color="#ECEFF4", fontsize=10)
    ax2.set_title("Humidity (%)", color="#ECEFF4", fontsize=10)
    ax3.set_title("Altitude (m)", color="#ECEFF4", fontsize=10)

    for ax in [ax1, ax2, ax3]:
        ax.tick_params(colors="#ECEFF4", labelsize=8)
        ax.spines['top'].set_visible(True)
        ax.spines['right'].set_visible(True)
        ax.spines['left'].set_color('#ECEFF4')
        ax.spines['bottom'].set_color('#ECEFF4')

    canvas_temp.draw()
    canvas_humidity.draw()
    canvas_altitude.draw()

    # به‌روزرسانی هر 1 ثانیه
    rt.after(1000, update_data)

update_data()

# نمودار 3 بعدی (اصلی)
fig_3d = plt.figure(figsize=(6, 5), facecolor="#2E3440", dpi=100)
ax_3d = fig_3d.add_subplot(111, projection='3d')
x_positions, y_positions, z_positions, vertical_lines = [], [], [], []

# پارامترهای شبیه‌سازی
initial_altitude, initial_velocity_z, initial_velocity_x, initial_velocity_y, acceleration, time_step = 300, 0, 5, 5, -9.8, 0.1
landing_time = (-initial_velocity_z - np.sqrt(initial_velocity_z**2 - 2 * acceleration * initial_altitude)) / acceleration

def create_earth(ax, radius=100):
    u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
    x, y, z = radius * np.cos(u) * np.sin(v), radius * np.sin(u) * np.sin(v), radius * np.cos(v)
    ax.plot_surface(x, y, z, color="blue", alpha=0.6)

def update_3d_plot():
    global x_positions, y_positions, z_positions, vertical_lines

    t = len(z_positions) * time_step
    if t <= landing_time:
        x = initial_velocity_x * t + random.uniform(-5, 5)
        y = initial_velocity_y * t + random.uniform(-5, 5)
        z = initial_altitude + initial_velocity_z * t + 0.5 * acceleration * t**2

        x_positions.append(x)
        y_positions.append(y)
        z_positions.append(z)
        vertical_lines.append((x, y, z))

        ax_3d.clear()
        create_earth(ax_3d)

        for line in vertical_lines:
            x_line, y_line, z_line = line
            ax_3d.plot([x_line, x_line], [y_line, y_line], [0, z_line], c='orange', linestyle='--', alpha=0.7)

        ax_3d.plot(x_positions, y_positions, z_positions, c='blue', label='Trajectory')
        ax_3d.scatter(x, y, z, c='red', s=50, label='Current Position')

        ax_3d.set_xlim(-200, 200)
        ax_3d.set_ylim(-200, 200)
        ax_3d.set_zlim(0, 400) 

        canvas_3d.draw()
    
    if t < landing_time:
        rt.after(int(time_step * 1000), update_3d_plot)  

# ایجاد Canvas برای نمودار 3 بعدی
canvas_3d = FigureCanvasTkAgg(fig_3d, master=frm_main)
canvas_3d.get_tk_widget().grid(row=0, column=2, padx=10, pady=5, sticky="nsew")

update_3d_plot()

# شروع حلقه اصلی رویداد
rt.mainloop()

# آزاد کردن دوربین پس از بسته شدن پنجره
cap.release()
