import mysql.connector
import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import time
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
    val = (datetime.now(), value)  # استفاده از زمان فعلی
    mycursor.execute(sql, val)
    mydb.commit()

# تابع برای استخراج آخرین داده‌ها از پایگاه داده
def fetch_last_sensor_data(limit=50):
    mycursor.execute("SELECT timestamp, value FROM sensor_data ORDER BY id DESC LIMIT %s", (limit,))
    results = mycursor.fetchall()
    timestamps = [row[0] for row in results]
    values = [row[1] for row in results]
    return timestamps[::-1], values[::-1]  # معکوس کردن لیست‌ها برای نمایش از قدیمی‌ترین به جدیدترین

# تنظیمات نمودار Real-Time
fig, ax = plt.subplots()
x_data, y_data = [], []

def update_plot(frame):
    global x_data, y_data

    # شبیه‌سازی ورود داده از سنسور
    random_value = random.uniform(0, 100)  # عدد تصادفی بین 0 تا 100
    save_sensor_data(random_value)  # ذخیره داده در پایگاه داده

    # استخراج آخرین داده‌ها از پایگاه داده
    timestamps, values = fetch_last_sensor_data(limit=50)

    # به‌روزرسانی داده‌ها
    x_data = [mdates.date2num(t) for t in timestamps]  # تبدیل تاریخ به فرمت قابل استفاده در Matplotlib
    y_data = values

    # تنظیمات نمودار
    ax.clear()
    ax.plot(x_data, y_data, label='Sensor Data', color='blue', marker='o')
    ax.set_title('Real-Time Sensor Data Visualization')
    ax.set_xlabel('Time')
    ax.set_ylabel('Value')
    ax.legend()

    # تنظیم محور x به صورت تاریخ و زمان
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S'))  # نمایش زمان به صورت ساعت:دقیقه:ثانیه
    fig.autofmt_xdate()  # تنظیم زاویه نوشتن برچسب‌های محور x برای قابلیت خواندن بیشتر

    # تنظیم محدوده محور x برای نمایش آخرین داده‌ها
    if len(x_data) > 0:
        ax.set_xlim(min(x_data), max(x_data))
    ax.set_ylim(0, 100)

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

# ایجاد انیمیشن Real-Time
ani = animation.FuncAnimation(fig, update_plot, interval=1000)  # به‌روزرسانی هر 1 ثانیه

# شروع شبیه‌سازی سنسور در Thread جداگانه
import threading
sensor_thread = threading.Thread(target=simulate_sensor_data, daemon=True)
sensor_thread.start()

# نمایش نمودار
plt.show()