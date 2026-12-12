import tkinter as tk
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import time

# تنظیمات پنجره اصلی
rt = tk.Tk()
rt.title("ENTA Team SAT2 - CMCP")
rt.geometry("1600x1000")

# ایجاد قاب برای اطلاعات
frm_info = tk.Frame(rt)
frm_info.pack(side=tk.TOP, padx=20, pady=20)

# نمایش اطلاعات سنسور
lbl_sensor_num = tk.Label(frm_info, text="Sensor number: 2")
lbl_sensor_num.grid(row=0, column=0, padx=10, pady=5)

lbl_radiation = tk.Label(frm_info, text="Radiation intensity: 1103.69 W/m²")
lbl_radiation.grid(row=1, column=0, padx=10, pady=5)

lbl_battery = tk.Label(frm_info, text="Battery voltage: 7.4 V")
lbl_battery.grid(row=2, column=0, padx=10, pady=5)

lbl_autonomy = tk.Label(frm_info, text="Autonomy: 100%")
lbl_autonomy.grid(row=3, column=0, padx=10, pady=5)

# نمایش اطلاعات جی‌پی‌اس
lbl_gps = tk.Label(frm_info, text="GPS Coordinates:")
lbl_gps.grid(row=0, column=1, padx=10, pady=5)

lbl_latitude = tk.Label(frm_info, text="Latitude: 36.97443008 decimal degrees")
lbl_latitude.grid(row=1, column=1, padx=10, pady=5)

lbl_longitude = tk.Label(frm_info, text="Longitude: -25.15649032 decimal degrees")
lbl_longitude.grid(row=2, column=1, padx=10, pady=5)

# ایجاد نمودارها با استفاده از Matplotlib
fig = plt.figure(figsize=(16, 10))

# نمودار 3 بعدی
ax = fig.add_subplot(221, projection='3d')

# تولید داده‌های تصادفی برای نمایش در نمودار 3 بعدی
x = np.random.rand(50)
y = np.random.rand(50)
z = np.ones(50) * 300  # ارتفاع اولیه 300 متر

scat = ax.scatter(x, y, z, c=z, cmap='viridis')
ax.set_title("3D Scatter Plot")
ax.set_xlabel("Latitude")
ax.set_ylabel("Longitude")
ax.set_zlabel("Altitude (m)")

# نمودار دما
ax1 = fig.add_subplot(222)
temp_data = []
temp_line, = ax1.plot([], [], lw=2, color='red')
ax1.set_title("Temperature over time")
ax1.set_xlabel("Time")
ax1.set_ylabel("Temperature (°C)")
ax1.set_xlim(0, 10)
ax1.set_ylim(0, 50)

# نمودار فشار
ax2 = fig.add_subplot(223)
pressure_data = []
pressure_line, = ax2.plot([], [], lw=2, color='green')
ax2.set_title("Pressure over time")
ax2.set_xlabel("Time")
ax2.set_ylabel("Pressure (hPa)")
ax2.set_xlim(0, 10)
ax2.set_ylim(900, 1100)

# نمودار دامنه
ax3 = fig.add_subplot(224)
amplitude_data = []
amplitude_line, = ax3.plot([], [], lw=2, color='blue')
ax3.set_title("Amplitude over time")
ax3.set_xlabel("Time")
ax3.set_ylabel("Amplitude")
ax3.set_xlim(0, 10)
ax3.set_ylim(0, 1)

canvas = FigureCanvasTkAgg(fig, master=rt)
canvas.draw()
canvas.get_tk_widget().pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)

# اطلاعات تله‌متری
lbl_telemetry = tk.Label(frm_info, text="Telemetry Data:")
lbl_telemetry.grid(row=0, column=2, padx=10, pady=5)

lbl_temp = tk.Label(frm_info, text="Temperature: 29.25°C")
lbl_temp.grid(row=1, column=2, padx=10, pady=5)

lbl_pressure = tk.Label(frm_info, text="Pressure: 1009.18 hPa")
lbl_pressure.grid(row=2, column=2, padx=10, pady=5)

lbl_altitude = tk.Label(frm_info, text="Altitude: 300 meters")
lbl_altitude.grid(row=3, column=2, padx=10, pady=5)

# اطلاعات دیگر
lbl_timestamp = tk.Label(frm_info, text="Timestamp: 17:51:39, 20/05/2016")
lbl_timestamp.grid(row=4, column=0, padx=10, pady=5)

lbl_interval = tk.Label(frm_info, text="Data sending time interval: 500 ms")
lbl_interval.grid(row=4, column=1, padx=10, pady=5)

lbl_buzzer = tk.Label(frm_info, text="Buzzer status: ON")
lbl_buzzer.grid(row=4, column=2, padx=10, pady=5)

# متغیرهای جهانی
scat = None

def update_plots():
    global temp_data, pressure_data, amplitude_data, z, scat

    # تولید داده‌های تصادفی برای نمایش در نمودارها
    temp_data.append(np.random.rand() * 50)
    pressure_data.append(np.random.rand() * 200 + 900)
    amplitude_data.append(np.random.rand())

    # کاهش ارتفاع به صورت گام‌های 25 متری
    z = [max(z_i - 25, 0) for z_i in z]
    if scat is not None:
        scat.remove()
    scat = ax.scatter(x, y, z, c=z, cmap='viridis')
    ax.set_title("3D Scatter Plot")
    ax.set_xlabel("Latitude")
    ax.set_ylabel("Longitude")
    ax.set_zlabel("Altitude (m)")

    temp_line.set_data(np.arange(len(temp_data)), temp_data)
    pressure_line.set_data(np.arange(len(pressure_data)), pressure_data)
    amplitude_line.set_data(np.arange(len(amplitude_data)), amplitude_data)

    ax1.set_xlim(0, len(temp_data))
    ax2.set_xlim(0, len(pressure_data))
    ax3.set_xlim(0, len(amplitude_data))

    lbl_altitude.config(text=f"Altitude: {int(z[-1])} meters")

    canvas.draw()
    rt.after(500, update_plots)

def start_update_plots():
    update_plots()
    rt.mainloop()

start_update_plots()

