import random
import tkinter as tk
from tkinter import ttk
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import cv2
from PIL import Image, ImageTk

# تنظیمات پنجره اصلی
rt = tk.Tk()
rt.title("ENTA Team SAT2 - CMCP")
rt.geometry("1600x1000")
rt.configure(bg="#2E3440")  # رنگ پس‌زمینه پنجره (تم تاریک)

# ایجاد منو
menu_bar = tk.Menu(rt)

# منوی فایل
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Exit", command=rt.quit)  # گزینه خروج
menu_bar.add_cascade(label="File", menu=file_menu)

rt.config(menu=menu_bar)

# ایجاد قاب برای اطلاعات
frm_info = tk.Frame(rt, bg="#3B4252")  # رنگ پس‌زمینه قاب اطلاعات
frm_info.pack(side=tk.TOP, padx=20, pady=20)

# نمایش اطلاعات سنسور (به فارسی)
lbl_sensor_num = tk.Label(frm_info, text="شماره سنسور: ۲", bg="#3B4252", fg="#ECEFF4", font=("Arial", 12))
lbl_sensor_num.grid(row=0, column=0, padx=10, pady=5, sticky="w")

lbl_radiation = tk.Label(frm_info, text="شدت تشعشع: ۱۱۰۳.۶۹ W/m²", bg="#3B4252", fg="#ECEFF4", font=("Arial", 12))
lbl_radiation.grid(row=1, column=0, padx=10, pady=5, sticky="w")

lbl_battery = tk.Label(frm_info, text="ولتاژ باتری: ۷.۴ V", bg="#3B4252", fg="#ECEFF4", font=("Arial", 12))
lbl_battery.grid(row=2, column=0, padx=10, pady=5, sticky="w")

lbl_autonomy = tk.Label(frm_info, text="خودکار بودن: ۱۰۰٪", bg="#3B4252", fg="#ECEFF4", font=("Arial", 12))
lbl_autonomy.grid(row=3, column=0, padx=10, pady=5, sticky="w")

# نمایش اطلاعات جی‌پی‌اس (به فارسی)
lbl_gps = tk.Label(frm_info, text="مختصات GPS:", bg="#3B4252", fg="#ECEFF4", font=("Arial", 12))
lbl_gps.grid(row=0, column=1, padx=10, pady=5, sticky="w")

lbl_latitude = tk.Label(frm_info, text="عرض جغرافیایی: ۵.۶.۹۷۴۴۳۰۰۸°", bg="#3B4252", fg="#ECEFF4", font=("Arial", 12))
lbl_latitude.grid(row=1, column=1, padx=10, pady=5, sticky="w")

lbl_longitude = tk.Label(frm_info, text="طول جغرافیایی: ۲۵.۱۵۶۴۹۰۳۲°", bg="#3B4252", fg="#ECEFF4", font=("Arial", 12))
lbl_longitude.grid(row=2, column=1, padx=10, pady=5, sticky="w")

# ایجاد قاب برای بخش لایو و نمودارها
frm_main = tk.Frame(rt, bg="#2E3440")
frm_main.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

# بخش لایو (دوربین لپ‌تاپ)
frm_live = tk.Frame(frm_main, bg="#2E3440")
frm_live.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

lbl_live = tk.Label(frm_live, text="Live Camera Feed", bg="#2E3440", fg="#ECEFF4", font=("Arial", 14, "bold"))
lbl_live.pack()

# ایجاد برچسب برای نمایش تصویر دوربین
lbl_camera = tk.Label(frm_live, bg="#2E3440")
lbl_camera.pack()

# تابع به‌روزرسانی تصویر دوربین
def update_camera():
    try:
        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (320, 240))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)
            lbl_camera.imgtk = imgtk
            lbl_camera.configure(image=imgtk)
        lbl_camera.after(10, update_camera)
    except Exception as e:
        print(f"Error in camera update: {e}")

# باز کردن دوربین
cap = cv2.VideoCapture(0)

# شروع به‌روزرسانی تصویر دوربین
update_camera()

# ایجاد نمودارهای دما، فشار و ارتفاع
fig_2d, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(5, 8), facecolor="#2E3440")  # کاهش عرض نمودارها
plt.subplots_adjust(hspace=1.2)  # افزایش فاصله بین نمودارها

# نمودار دما
temp_data = []
temp_line, = ax1.plot([], [], lw=2, color='red')
ax1.set_title("Temp over Time", color="#ECEFF4", fontsize=12)
ax1.set_xlabel("Time (s)", color="#ECEFF4", fontsize=10)
ax1.set_ylabel("Temp (°C)", color="#ECEFF4", fontsize=10)
ax1.set_xlim(0, 10)
ax1.set_ylim(0, 50)
ax1.tick_params(colors="#ECEFF4")

# نمودار فشار
pressure_data = []
pressure_line, = ax2.plot([], [], lw=2, color='blue')
ax2.set_title("Pressure over Time", color="#ECEFF4", fontsize=12)
ax2.set_xlabel("Time (s)", color="#ECEFF4", fontsize=10)
ax2.set_ylabel("Pressure (hPa)", color="#ECEFF4", fontsize=10)
ax2.set_xlim(0, 10)
ax2.set_ylim(900, 1100)
ax2.tick_params(colors="#ECEFF4")

# نمودار ارتفاع
altitude_data = []
altitude_line, = ax3.plot([], [], lw=2, color='green')
ax3.set_title("Altitude over Time", color="#ECEFF4", fontsize=12)
ax3.set_xlabel("Time (s)", color="#ECEFF4", fontsize=10)
ax3.set_ylabel("Altitude (m)", color="#ECEFF4", fontsize=10)
ax3.set_xlim(0, 10)
ax3.set_ylim(0, 400)
ax3.tick_params(colors="#ECEFF4")

# ایجاد Canvas برای نمودارهای 2 بعدی
canvas_2d = FigureCanvasTkAgg(fig_2d, master=frm_main)
canvas_2d.draw()
canvas_2d.get_tk_widget().grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

# ایجاد نمودار 3 بعدی برای شبیه‌سازی فرود
fig_3d = plt.figure(figsize=(16, 8))  # افزایش اندازه نمودار 3 بعدی
ax_3d = fig_3d.add_subplot(111, projection='3d')

# لیست برای ذخیره موقعیت‌ها
x_positions = []
y_positions = []
z_positions = []

# پارامترهای شبیه‌سازی فرود
initial_altitude = 300  # ارتفاع اولیه به متر
initial_velocity_z = 0  # سرعت اولیه در محور Z به متر بر ثانیه
initial_velocity_x = 5  # سرعت اولیه در محور X به متر بر ثانیه
initial_velocity_y = 5  # سرعت اولیه در محور Y به متر بر ثانیه
acceleration = -9.8     # شتاب جاذبه به متر بر مجذور ثانیه
time_step = 0.1         # گام زمانی به ثانیه

# محاسبه زمان فرود
landing_time = (-initial_velocity_z - np.sqrt(initial_velocity_z**2 - 2 * acceleration * initial_altitude)) / acceleration

# تابع ایجاد زمین
def create_earth(ax, radius=100):
    u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
    x = radius * np.cos(u) * np.sin(v)
    y = radius * np.sin(u) * np.sin(v)
    z = radius * np.cos(v)
    ax.plot_surface(x, y, z, color="blue", alpha=0.6)

# تابع ایجاد اتمسفر
def create_atmosphere(ax, radius=110, alpha=0.2):
    u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
    x = radius * np.cos(u) * np.sin(v)
    y = radius * np.sin(u) * np.sin(v)
    z = radius * np.cos(v)
    ax.plot_surface(x, y, z, color="lightblue", alpha=alpha)



# لیست برای ذخیره خطوط عمودی
vertical_lines = []

# تابع به‌روزرسانی شبیه‌سازی فرود
def update_3d_plot():
    global x_positions, y_positions, z_positions, vertical_lines

    t = len(z_positions) * time_step
    if t <= landing_time:
        # محاسبه موقعیت جدید با افزودن نویز
        x = initial_velocity_x * t + random.uniform(-5, 5)  # افزودن نویز به مختصات X
        y = initial_velocity_y * t + random.uniform(-5, 5)  # افزودن نویز به مختصات Y
        z = initial_altitude + initial_velocity_z * t + 0.5 * acceleration * t**2
        
        # ذخیره موقعیت‌ها
        x_positions.append(x)
        y_positions.append(y)
        z_positions.append(z)
        
        # اضافه کردن خط عمودی جدید به لیست
        vertical_lines.append((x, y, z))
        
        # پاک کردن نمودار
        ax_3d.clear()        
        # رسم تمام خطوط عمودی قبلی
        for line in vertical_lines:
            x_line, y_line, z_line = line
            ax_3d.plot([x_line, x_line], [y_line, y_line], [0, z_line], c='orange', linestyle='--', alpha=0.7)
        
        # رسم مسیر حرکت در هوا
        ax_3d.plot(x_positions, y_positions, z_positions, c='blue', label='Trajectory')
        
        # رسم موقعیت فعلی
        ax_3d.scatter(x, y, z, c='red', s=100, label='Current Position')
        
        # تنظیمات نمودار
        ax_3d.set_xlim(-200, 200)
        ax_3d.set_ylim(-200, 200)
        ax_3d.set_zlim(0, 400)
        
        ax_3d.set_xlabel('X (m)', fontsize=10, color="#ECEFF4")
        ax_3d.set_ylabel('Y (m)', fontsize=10, color="#ECEFF4")
        ax_3d.set_zlabel('Altitude (m)', fontsize=10, color="#ECEFF4")
        ax_3d.set_title('Spacecraft Descent Simulation with Deviation', fontsize=12, color="#ECEFF4")
        ax_3d.legend(fontsize=10)
        
        canvas_3d.draw()
    
    if t < landing_time:
        rt.after(int(time_step * 1000), update_3d_plot)  # به‌روزرسانی هر time_step ثانیه

# ایجاد Canvas برای نمودار 3 بعدی
canvas_3d = FigureCanvasTkAgg(fig_3d, master=frm_main)
canvas_3d.draw()
canvas_3d.get_tk_widget().grid(row=1, column=0, padx=10, pady=10, sticky="nsew", columnspan=2)

# تابع به‌روزرسانی نمودارهای دما، فشار و ارتفاع
def update_2d_plots():
    global temp_data, pressure_data, altitude_data

    # تولید داده‌های تصادفی برای دما و فشار
    temp_data.append(random.uniform(20, 30))
    pressure_data.append(random.uniform(1000, 1020))

    # شبیه‌سازی ارتفاع
    t = len(altitude_data) * time_step
    if t <= landing_time:
        z = initial_altitude + initial_velocity_z * t + 0.5 * acceleration * t**2
        altitude_data.append(z)
    else:
        altitude_data.append(0)  # پس از فرود، ارتفاع صفر است

    # به‌روزرسانی نمودارها
    temp_line.set_data(range(len(temp_data)), temp_data)
    pressure_line.set_data(range(len(pressure_data)), pressure_data)
    altitude_line.set_data(range(len(altitude_data)), altitude_data)

    ax1.set_xlim(0, len(temp_data))
    ax2.set_xlim(0, len(pressure_data))
    ax3.set_xlim(0, len(altitude_data))

    canvas_2d.draw()
    rt.after(int(time_step * 1000), update_2d_plots)  # به‌روزرسانی هر time_step ثانیه

# شروع به‌روزرسانی نمودارها
update_2d_plots()
update_3d_plot()

# تنظیم وزن سطرها و ستون‌ها برای چیدمان بهتر
frm_main.grid_rowconfigure(0, weight=1)
frm_main.grid_rowconfigure(1, weight=1)
frm_main.grid_columnconfigure(0, weight=1)
frm_main.grid_columnconfigure(1, weight=1)

# شروع حلقه اصلی رویداد
rt.mainloop()

# آزاد کردن دوربین پس از بسته شدن پنجره
cap.release()