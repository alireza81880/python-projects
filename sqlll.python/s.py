import mysql.connector
import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import time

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
CREATE TABLE IF NOT EXISTS real_time_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME NOT NULL,
    value FLOAT NOT NULL
)
""")

# تابع برای ذخیره داده جدید در پایگاه داده
def save_data(value):
    sql = "INSERT INTO real_time_data (timestamp, value) VALUES (%s, %s)"
    val = (time.strftime('%Y-%m-%d %H:%M:%S'), value)
    mycursor.execute(sql, val)
    mydb.commit()

# تابع برای استخراج آخرین داده‌ها از پایگاه داده
def fetch_last_data(limit=50):
    mycursor.execute("SELECT timestamp, value FROM real_time_data ORDER BY id DESC LIMIT %s", (limit,))
    results = mycursor.fetchall()
    timestamps = [row[0] for row in results]
    values = [row[1] for row in results]
    return timestamps[::-1], values[::-1]  # معکوس کردن لیست‌ها برای نمایش از قدیمی‌ترین به جدیدترین

# تنظیمات نمودار Real-Time
fig, ax = plt.subplots()
x_data, y_data = [], []

def update_plot(frame):
    global x_data, y_data

    # تولید عدد تصادفی
    random_value = random.uniform(0, 100)

    # ذخیره داده جدید در پایگاه داده
    save_data(random_value)

    # استخراج آخرین داده‌ها از پایگاه داده
    timestamps, values = fetch_last_data(limit=50)

    # به‌روزرسانی داده‌ها
    x_data = [time.mktime(t.timetuple()) for t in timestamps]  # تبدیل زمان به فرمت تایم‌استمپ
    y_data = values

    # تنظیمات محور x برای نمایش زمان
    ax.clear()
    ax.plot(x_data, y_data, label='Real-Time Data', color='blue', marker='o')
    ax.set_title('Real-Time Data Visualization')
    ax.set_xlabel('Time')
    ax.set_ylabel('Value')
    ax.legend()

    # تنظیم محدوده محور x برای نمایش آخرین داده‌ها
    if len(x_data) > 0:
        ax.set_xlim(min(x_data), max(x_data))
    ax.set_ylim(0, 100)

# ایجاد انیمیشن Real-Time
ani = animation.FuncAnimation(fig, update_plot, interval=1000)  # به‌روزرسانی هر 1 ثانیه

# نمایش نمودار
plt.show()