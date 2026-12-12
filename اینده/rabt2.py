import tkinter as tk
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import time

# تنظیمات پنجره اصلی
root = tk.Tk()
root.title("ENTA Team SAT2 - CMCP")
root.geometry("1600x1000")

# ایجاد قاب برای اطلاعات
frame_info = tk.Frame(root)
frame_info.pack(side=tk.TOP, padx=20, pady=20)

# نمایش اطلاعات سنسور
label_sensor_num = tk.Label(frame_info, text="Sensor number: 2")
label_sensor_num.grid(row=0, column=0, padx=10, pady=5)

label_radiation = tk.Label(frame_info, text="Radiation ")
label_radiation.grid(row=1, column=0, padx=10, pady=5)

label_battery = tk.Label(frame_info, text="Battery voltage: 7.4 V")
label_battery.grid(row=2, column=0, padx=10, pady=5)

label_autonomy = tk.Label(frame_info, text="Autonomy: 100%")
label_autonomy.grid(row=3, column=0, padx=10, pady=5)

# نمایش اطلاعات جی‌پی‌اس
label_gps = tk.Label(frame_info, text="GPS Coordinates:")
label_gps.grid(row=0, column=1, padx=10, pady=5)

label_latitude = tk.Label(frame_info, text="Latitude:  degrees")
label_latitude.grid(row=1, column=1, padx=10, pady=5)

label_longitude = tk.Label(frame_info, text="Longitude:  degrees")
label_longitude.grid(row=2, column=1, padx=10, pady=5)

# ایجاد نمودارها با استفاده از Matplotlib
fig = plt.figure(figsize=(16, 10))

# نمودار 3 بعدی
ax = fig.add_subplot(221, projection='3d')

# تولید داده‌های تصادفی برای نمایش در نمودار 3 بعدی
x = np.random.rand(50)
y = np.random.rand(50)
z = np.ones(50) * 300  # ارتفاع اولیه 300 متر

ax.scatter(x, y, z, c=z, cmap='viridis')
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

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.draw()
canvas.get_tk_widget().pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)

# اطلاعات تله‌متری
label_telemetry = tk.Label(frame_info, text="Telemetry Data:")
label_telemetry.grid(row=0, column=2, padx=10, pady=5)

label_temp = tk.Label(frame_info, text="Temperature: 29.25°C")
label_temp.grid(row=1, column=2, padx=10, pady=5)

label_pressure = tk.Label(frame_info, text="Pressure: 1009.18 hPa")
label_pressure.grid(row=2, column=2, padx=10, pady=5)

label_altitude = tk.Label(frame_info, text="Altitude: 300 meters")
label_altitude.grid(row=3, column=2, padx=10, pady=5)

# اطلاعات دیگر
label_timestamp = tk.Label(frame_info, text="Timestamp: 17:51:39, ")
label_timestamp.grid(row=4, column=0, padx=10, pady=5)

label_interval = tk.Label(frame_info, text="Data sending time interval:")
label_interval.grid(row=4, column=1, padx=10, pady=5)

label_buzzer = tk.Label(frame_info, text="Buzzer status: ON")
label_buzzer.grid(row=4, column=2, padx=10, pady=5)

def update_plots():
    global temp_data, pressure_data, amplitude_data, z

    # تولید داده‌های تصادفی برای نمایش در نمودارها
    temp_data.append(np.random.rand() * 50)
    pressure_data.append(np.random.rand() * 200 + 900)
    amplitude_data.append(np.random.rand())

    # کاهش ارتفاع به صورت گام‌های 25 متری
    z = max(z - 25, 0)
    ax.clear()
    ax.scatter(x, y, z, c=z, cmap='viridis')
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

    label_altitude.config(text=f"Altitude: {int(z)} meters")

    canvas.draw()
    root.after(500, update_plots)

update_plots()
root.mainloop()
1338849879936update_plots