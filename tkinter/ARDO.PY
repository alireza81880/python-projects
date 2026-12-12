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
    host="localhost",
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
                        current_time = datetime.now() 
                        with data_lock:
                            x_data.append(current_time)  
                            y_data.append(value)       
                        
                        save_to_database(current_time, value)
                        
                        save_to_excel(current_time, value)
                        print(f"Received and saved: {value} at {current_time}")
                    except ValueError:
                        print(f"Invalid data received: {line}")
            time.sleep(0.1)  
    except Exception as e:
        print(f"Serial error: {e}")


def save_to_excel(timestamp, value):
    try:
      
        if not os.path.exists("sensor_data.xlsx"):
         
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Sensor Data"
           
            sheet['A1'] = "Date"
            sheet['B1'] = "Time"
            sheet['C1'] = "Value"
            row = 2  
        else:
           
            workbook = load_workbook("sensor_data.xlsx")
            sheet = workbook["Sensor Data"]
            row = sheet.max_row + 1  
        date_part = timestamp.date()  
        time_part = timestamp.time() 
        sheet[f"A{row}"] = date_part 
        sheet[f"B{row}"] = time_part
        sheet[f"C{row}"] = value     
        sheet[f"A{row}"].number_format = numbers.FORMAT_DATE_XLSX14
        sheet[f"B{row}"].number_format = numbers.FORMAT_DATE_TIME1
        # ذخیره فایل
        workbook.save("sensor_data.xlsx")
        print(f"Data saved to Excel: {date_part}, {time_part}, {value}")
    except Exception as e:
        print(f"Excel error: {e}")


def update_plot(frame):
    global last_step_time
    with data_lock:
   
        if len(x_data) > 50:
            x_data.pop(0)
            y_data.pop(0)

        if paused and last_step_time is not None:
            fetch_new_data_from_db(last_step_time)

  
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

        ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S')) 
        fig.autofmt_xdate()  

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
def generate_pygal_chart():
    try:
        mycursor.execute("SELECT timestamp, value FROM arduino_data ORDER BY timestamp ASC")
        results=mycursor.fetchall()
        timetamps=[row[0] for row in results]
        values=[row[1] for row in results]
        labels=[ts.strftime('%H:%M:%S') for ts in timetamps]
        line_chart=pygal.Line()
        line_chart._title='Arduino Sensor Data Visualization'
        line_chart.x_labels=labels
        line_chart.add('Sensor Value',values)
        chart_filename="sensor_data_chart.svg"
        line_chart.render_to_file(chart_filename)
        print(f"Pygal chart saved as {chart_filename}")
        
    except Exception as e:
        print(f"Error generating pygal chart: {e}")
def exit_and_generate_chart():
    print("Exiting the application and generating the pygal chart...")
    window.quit()
    generate_pygal_chart()
def pause_plot():
    global paused
    paused = True
    print("Plot paused.")


def step_plot():
    global paused, last_step_time
    paused = True
    last_step_time = datetime.now()
    print("Plot stepped. Resuming after fetching new data...")
    ani.event_source.stop() 
    fetch_new_data_from_db(last_step_time)  
    ani.event_source.start()  

def resume_plot():
    global paused
    paused = False
    print("Plot resumed.")


window = Tk()
window.title("Real-Time Arduino Data Plot")
window.geometry("800x600")


menubar = Menu(window)
option = Menu(menubar, tearoff=0)
option.add_command(label="Pause", command=pause_plot)
option.add_command(label="Step", command=step_plot)
option.add_command(label="Resume", command=resume_plot)
option.add_command(label="Exit", command=exit_and_generate_chart)
menubar.add_cascade(label="Options", menu=option)
window.config(menu=menubar)


fig, ax = plt.subplots()


ani = animation.FuncAnimation(fig, update_plot, interval=1000)  # به‌روزرسانی هر 1 ثانیه


canvas = FigureCanvasTkAgg(fig, master=window)
canvas.get_tk_widget().pack(side=TOP, fill=BOTH, expand=True)


data_thread = threading.Thread(target=read_arduino_data, daemon=True)
data_thread.start()

# اجرای حلقه اصلی Tkinter
window.mainloop()