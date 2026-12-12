from tkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import time
import sys
import threading
from datetime import datetime, timedelta
import matplotlib.dates as mdates
import serial
import mysql.connector
from openpyxl import Workbook, load_workbook
from openpyxl.styles import numbers
import os  # Import کتابخانه os برای چک کردن وجود فایل
import pygal
import json
import pandas as pd

# لیست‌های برای ذخیره داده‌ها
x_data = []
y_data = []

# Lock برای مدیریت Thread Safe
data_lock = threading.Lock()

# تنظیمات پورت سریال Arduino
SERIAL_PORT = 'COM7'  # جایگزین کنید با پورت سریال Arduino (مانند 'COM4' یا '/dev/ttyUSB0')
BAUD_RATE = 9600      # نرخ baud Arduino

# متغیر برای حالت Pause
paused = False
last_step_time = None

# اتصال به پایگاه داده MySQL
mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    port="3306",
    password="your_password",
    database="mydatabase"
)
mycursor = mydb.cursor()

# ایجاد جدول (اگر قبلاً وجود ندارد)
mycursor.execute("""
CREATE TABLE IF NOT EXISTS arduino_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp DATETIME NOT NULL,
    value FLOAT NOT NULL
)
""")

# تابع برای ذخیره داده در پایگاه داده
def save_to_database(timestamp, value):
    try:
        sql = "INSERT INTO arduino_data (timestamp, value) VALUES (%s, %s)"
        val = (timestamp, value)
        mycursor.execute(sql, val)
        mydb.commit()
        print(f"Data saved to database: {timestamp}, {value}")
    except Exception as e:
        print(f"Database error: {e}")

# تابع برای خواندن داده‌های سریال از Arduino
def read_arduino_data():
    global last_step_time
    try:
        # اتصال به پورت سریال Arduino
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        while True:
            if not paused or last_step_time is not None:  # فقط در حالت فعال یا بعد از Step به‌روزرسانی شود
                if ser.in_waiting > 0:  # بررسی وجود داده در پورت سریال
                    line = ser.readline().decode('utf-8').strip()  # خواندن خط داده
                    try:
                        value = float(line)  # تبدیل داده به عدد اعشاری
                        current_time = datetime.now()  # زمان فعلی
                        with data_lock:
                            x_data.append(current_time)  # زمان فعلی
                            y_data.append(value)        # مقدار دریافتی
                        # ذخیره داده در پایگاه داده
                        save_to_database(current_time, value)
                        # ذخیره داده در فایل Excel
                        save_to_excel(current_time, value)
                        print(f"Received and saved: {value} at {current_time}")
                    except ValueError:
                        print(f"Invalid data received: {line}")
            time.sleep(0.1)  # تاخیر کوتاه برای جلوگیری از استفاده زیاد CPU
    except Exception as e:
        print(f"Serial error: {e}")

# تابع برای ذخیره داده در فایل Excel
def save_to_excel(timestamp, value):
    try:
        # ایجاد یا بازکردن فایل Excel
        if not os.path.exists("sensor_data.xlsx"):
            # ایجاد فایل جدید
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Sensor Data"
            # سرصفحه‌های ستون‌ها: تاریخ، زمان، و مقدار
            sheet['A1'] = "Date"
            sheet['B1'] = "Time"
            sheet['C1'] = "Value"
            row = 2  # شروع از ردیف دوم
        else:
            # بازکردن فایل موجود
            workbook = load_workbook("sensor_data.xlsx")
            sheet = workbook["Sensor Data"]
            row = sheet.max_row + 1  # پیدا کردن آخرین ردیف

        # تجزیه timestamp به تاریخ و زمان
        date_part = timestamp.date()  # تنها تاریخ
        time_part = timestamp.time()  # تنها زمان

        # ذخیره داده‌ها در فایل Excel
        sheet[f"A{row}"] = date_part  # تاریخ در ستون A
        sheet[f"B{row}"] = time_part  # زمان در ستون B
        sheet[f"C{row}"] = value      # مقدار در ستون C

        # تنظیم فرمت تاریخ و زمان
        sheet[f"A{row}"].number_format = numbers.FORMAT_DATE_XLSX14  # فرمت تاریخ (YYYY-MM-DD)
        sheet[f"B{row}"].number_format = numbers.FORMAT_DATE_TIME1      # فرمت زمان (HH:MM)

        # ذخیره فایل
        workbook.save("sensor_data.xlsx")
        print(f"Data saved to Excel: {date_part}, {time_part}, {value}")
    except Exception as e:
        print(f"Excel error: {e}")

# تابع برای تبدیل فایل Excel به JSON
def excel_to_json(excel_file, json_file):
    try:
        # چک کردن وجود فایل Excel
        if not os.path.exists(excel_file):
            print(f"Excel file '{excel_file}' not found.")
            return

        # خواندن فایل Excel با pandas
        df = pd.read_excel(excel_file)

        # چک کردن وجود داده در DataFrame
        if df.empty:
            print(f"No data found in Excel file '{excel_file}'.")
            return

        # تبدیل به JSON
        json_data = df.to_json(orient='records', date_format='iso', force_ascii=False)

        # ذخیره فایل JSON
        with open(json_file, 'w', encoding='utf-8') as file:
            file.write(json_data)

        print(f"Excel file '{excel_file}' successfully converted to JSON file '{json_file}'.")
    except Exception as e:
        print(f"Error converting Excel to JSON: {e}")

# تابع برای تولید گراف با pygal
def generate_pygal_chart():
    try:
        # خواندن داده‌ها از پایگاه داده
        mycursor.execute("SELECT timestamp, value FROM arduino_data ORDER BY timestamp ASC")
        results = mycursor.fetchall()

        # استخراج تاریخ‌ها و مقادیر
        timestamps = [row[0] for row in results]
        values = [row[1] for row in results]

        # تبدیل تاریخ‌ها به رشته‌های قابل نمایش
        labels = [ts.strftime('%H:%M:%S') for ts in timestamps]

        # ایجاد گراف pygal
        line_chart = pygal.Line()
        line_chart.title = 'Arduino Sensor Data Visualization'
        line_chart.x_labels = labels
        line_chart.add('Sensor Value', values)

        # ذخیره گراف در فایل SVG
        chart_filename = "sensor_data_chart.svg"
        line_chart.render_to_file(chart_filename)
        print(f"Pygal chart saved as {chart_filename}")

        # اختیاری: تبدیل فایل SVG به PNG
        try:
            import cairosvg
            png_filename = "sensor_data_chart.png"
            cairosvg.svg2png(url=chart_filename, write_to=png_filename)
            print(f"Pygal chart also saved as {png_filename}")
        except ImportError:
            print("cairosvg is not installed. Skipping PNG conversion.")
    except Exception as e:
        print(f"Error generating pygal chart: {e}")

# تابع برای خروج از برنامه و به‌روزرسانی فایل‌ها
def exit_and_update_files():
    print("Exiting the application and updating files...")
    
    # توقف حلقه اصلی Tkinter
    window.quit()

    # به‌روزرسانی فایل Excel
    update_excel_file()

    # به‌روزرسانی فایل JSON از فایل Excel
    if os.path.exists("sensor_data.xlsx"):
        excel_to_json("sensor_data.xlsx", "sensor_data.json")
    else:
        print("Excel file 'sensor_data.xlsx' not found. JSON file not generated.")

    # تولید گراف pygal
    generate_pygal_chart()

# تابع برای به‌روزرسانی فایل Excel
def update_excel_file():
    try:
        # خواندن داده‌های موجود در پایگاه داده
        mycursor.execute("SELECT timestamp, value FROM arduino_data ORDER BY timestamp ASC")
        results = mycursor.fetchall()

        # ایجاد یا بازکردن فایل Excel
        if not os.path.exists("sensor_data.xlsx"):
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Sensor Data"
            # سرصفحه‌های ستون‌ها: تاریخ، زمان، و مقدار
            sheet['A1'] = "Date"
            sheet['B1'] = "Time"
            sheet['C1'] = "Value"
            row = 2  # شروع از ردیف دوم
        else:
            workbook = load_workbook("sensor_data.xlsx")
            sheet = workbook["Sensor Data"]
            row = sheet.max_row + 1  # پیدا کردن آخرین ردیف

        # اضافه کردن داده‌های جدید به فایل Excel
        for row_data in results:
            timestamp, value = row_data
            date_part = timestamp.date()  # تنها تاریخ
            time_part = timestamp.time()  # تنها زمان

            # اضافه کردن داده‌ها به فایل Excel
            sheet[f"A{row}"] = date_part
            sheet[f"B{row}"] = time_part
            sheet[f"C{row}"] = value

            # تنظیم فرمت تاریخ و زمان
            sheet[f"A{row}"].number_format = numbers.FORMAT_DATE_XLSX14  # فرمت تاریخ (YYYY-MM-DD)
            sheet[f"B{row}"].number_format = numbers.FORMAT_TIME_1       # فرمت زمان (HH:MM)

            row += 1

        # ذخیره فایل Excel
        workbook.save("sensor_data.xlsx")
        print(f"Excel file 'sensor_data.xlsx' updated successfully.")
    except Exception as e:
        print(f"Error updating Excel file: {e}")

# تابع برای به‌روزرسانی نمودار
def update_plot(frame):
    global last_step_time
    with data_lock:
        # حذف داده‌های قدیمی (تنها آخرین 50 داده نگهداری می‌شود)
        if len(x_data) > 50:
            x_data.pop(0)
            y_data.pop(0)

        # اگر در حالت Pause هستیم، داده‌های جدید را از پایگاه داده خوانده و به نمودار اضافه کن
        if paused and last_step_time is not None:
            fetch_new_data_from_db(last_step_time)

        # تنظیمات نمودار
        ax.clear()
        if len(x_data) > 0:
            ax.plot(x_data, y_data, label='Arduino Data', color='blue', marker='o')
            ax.set_xlim(min(x_data), max(x_data))
        else:
            ax.set_xlim(datetime.now() - timedelta(seconds=10), datetime.now())
        ax.set_ylim(0, 100)
        ax.set_title('Real-Time Arduino Data Visualization')
        ax.set_xlabel('Time')
        ax.set_ylabel('Value')
        ax.legend()
        # تنظیم محور x به صورت تاریخ و زمان
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S'))  # نمایش زمان به صورت ساعت:دقیقه:ثانیه
        fig.autofmt_xdate()  # تنظیم زاویه نوشتن برچسب‌های محور x برای قابلیت خواندن بیشتر

# تابع برای خواندن داده‌های جدید از پایگاه داده
def fetch_new_data_from_db(start_time):
    try:
        query = "SELECT timestamp, value FROM arduino_data WHERE timestamp > %s ORDER BY timestamp ASC"
        mycursor.execute(query, (start_time,))
        results = mycursor.fetchall()
        for row in results:
            timestamp, value = row
            if timestamp > last_step_time:
                with data_lock:
                    x_data.append(timestamp)
                    y_data.append(value)
                last_step_time = timestamp
                # ذخیره داده در فایل Excel
                save_to_excel(timestamp, value)
    except Exception as e:
        print(f"Error fetching new data from database: {e}")

# تابع برای Pause نمودار
def pause_plot():
    global paused
    paused = True
    print("Plot paused.")

# تابع برای Step نمودار
def step_plot():
    global paused, last_step_time
    paused = True
    last_step_time = datetime.now()
    print("Plot stepped. Resuming after fetching new data...")
    ani.event_source.stop()  # متوقف کردن انیمیشن
    fetch_new_data_from_db(last_step_time)  # خواندن داده‌های جدید
    ani.event_source.start()  # دوباره شروع انیمیشن

# تابع برای Resume نمودار
def resume_plot():
    global paused
    paused = False
    print("Plot resumed.")

# ایجاد پنجره اصلی Tkinter
window = Tk()
window.title("Real-Time Arduino Data Plot")
window.geometry("800x600")

# تنظیمات منو
menubar = Menu(window)
option = Menu(menubar, tearoff=0)
option.add_command(label="Pause", command=pause_plot)
option.add_command(label="Step", command=step_plot)
option.add_command(label="Resume", command=resume_plot)
option.add_command(label="Exit", command=exit_and_update_files)  # خروج و به‌روزرسانی فایل‌ها
menubar.add_cascade(label="Options", menu=option)
window.config(menu=menubar)

# ایجاد نمودار
fig, ax = plt.subplots()

# ایجاد انیمیشن Real-Time
ani = animation.FuncAnimation(fig, update_plot, interval=1000)  # به‌روزرسانی هر 1 ثانیه

# اضافه کردن نمودار به پنجره Tkinter
canvas = FigureCanvasTkAgg(fig, master=window)
canvas.get_tk_widget().pack(side=TOP, fill=BOTH, expand=True)

# شروع Thread برای خواندن داده‌های Arduino
data_thread = threading.Thread(target=read_arduino_data, daemon=True)
data_thread.start()
# اجرای حلقه اصلی Tkinter
window.mainloop()