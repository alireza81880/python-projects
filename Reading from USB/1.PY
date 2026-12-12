import serial
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# تنظیمات پورت سریال
ser = serial.Serial('COM6', 9600, timeout=1)  # مطمئن شوید که COM3 با پورت سریال شما منطبق است

# آرایه‌های ذخیره داده
x_data = []
y_data = []

fig, ax = plt.subplots()

def update(frame):
    line = ser.readline().decode().strip()
    if line.isdigit():
        y = int(line)
        x_data.append(len(x_data))
        y_data.append(y)
        
        ax.clear()
        ax.plot(x_data, y_data, label='Sensor Data', color='blue')
        ax.set_xlim(0, len(x_data))
        ax.set_ylim(0, 1023)  # محدوده‌ی داده‌های آنالوگ آردوینو از 0 تا 1023 است
        ax.set_title('Real-Time Sensor Data')
        ax.set_xlabel('Time')
        ax.set_ylabel('Sensor Value')
        ax.legend()

ani = animation.FuncAnimation(fig, update, interval=100)
plt.show()

ser.close()
