from tkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import time
import sys
import mysql.connector
import random
import threading
from datetime import datetime
import matplotlib.dates as mdates

# اتصال به پایگاه داده MySQL
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    port="3306",
    password="your_password",
    database="mydatabase"
)
mycursor = mydb.cursor()

# ایجاد جدول (اگر قبلاً وجود ندارد)
mycursor.execute("""
CREATE TABLE IF NOT EXISTS sensor_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME NOT NULL,
    value FLOAT NOT NULL
)
""")

# تابع برای ذخیره داده جدید در پایگاه داده
def save_sensor_data(value):
    sql = "INSERT INTO sensor_data (timestamp, value) VALUES (%s, %s)"
    val = (datetime.now(), value)
    mycursor.execute(sql, val)
    mydb.commit()

# تابع برای استخراج آخرین داده‌ها از پایگاه داده
def fetch_last_sensor_data(limit=50):
    mycursor.execute("SELECT timestamp, value FROM sensor_data ORDER BY id DESC LIMIT %s", (limit,))
    results = mycursor.fetchall()
    timestamps = [row[0] for row in results]
    values = [row[1] for row in results]
    return timestamps[::-1], values[::-1]

# تابع برای شبیه‌سازی ورود داده‌های سنسور
def simulate_sensor_data():
    while True:
        # شبیه‌سازی ورود داده از سنسور
        random_value = random.uniform(0, 100)  # عدد تصادفی بین 0 تا 100
        save_sensor_data(random_value)  # ذخیره داده در پایگاه داده

        # انتظار تصادفی بین 0 تا 10 ثانیه
        sleep_time = random.uniform(0, 10)
        print(f"Sleeping for {sleep_time:.2f} seconds...")
        time.sleep(sleep_time)

# تابع برای به‌روزرسانی نمودار
def update_plot(frame):
    global x_data, y_data
    # استخراج آخرین داده‌ها از پایگاه داده
    timestamps, values = fetch_last_sensor_data(limit=50)

    # به‌روزرسانی داده‌ها
    x_data = [mdates.date2num(t) for t in timestamps]  # تبدیل تاریخ به فرمت قابل استفاده در Matplotlib
    y_data = values

    # تنظیمات نمودار
    ax.clear()
    if len(x_data) > 0:
        ax.plot(x_data, y_data, label='Sensor Data', color='blue', marker='o')
        ax.set_xlim(min(x_data), max(x_data))
    else:
        ax.set_xlim(datetime.now().timestamp() - 10, datetime.now().timestamp())
    ax.set_ylim(0, 100)
    ax.set_title('Real-Time Sensor Data Visualization')
    ax.set_xlabel('Time')
    ax.set_ylabel('Value')
    ax.legend()

    # تنظیم محور x به صورت تاریخ و زمان
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S'))  # نمایش زمان به صورت ساعت:دقیقه:ثانیه
    fig.autofmt_xdate()  # تنظیم زاویه نوشتن برچسب‌های محور x برای قابلیت خواندن بیشتر

# ایجاد پنجره اصلی Tkinter
window = Tk()
window.title("Real-Time Sensor Data Plot")
window.geometry("800x600")

# تنظیمات منو
menubar = Menu(window)
option = Menu(menubar, tearoff=0)
option.add_command(label="Exit", command=sys.exit)
menubar.add_cascade(label="Option", menu=option)
window.config(menu=menubar)

# ایجاد نمودار
fig, ax = plt.subplots()
x_data, y_data = [], []

# ایجاد انیمیشن Real-Time
ani = animation.FuncAnimation(fig, update_plot, interval=1000)  # به‌روزرسانی هر 1 ثانیه

# اضافه کردن نمودار به پنجره Tkinter
canvas = FigureCanvasTkAgg(fig, master=window)
canvas.get_tk_widget().pack(side=TOP, fill=BOTH, expand=True)

# شروع Thread برای شبیه‌سازی سنسور
sensor_thread = threading.Thread(target=simulate_sensor_data, daemon=True)
sensor_thread.start()

# اجرای حلقه اصلی Tkinter
window.mainloop()