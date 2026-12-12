from tkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import time
import sys
window = Tk()
window.title("Real-Time Plot Selector")
window.geometry("800x600")
def plt2():
    x_data = []
    y1_data = []
    y2_data = []

    fig, ax = plt.subplots()

    def update(frame):
        x_data.append(len(x_data))
        y1_data.append(np.sin(0.1 * len(x_data)))
        y2_data.append(np.cos(0.1 * len(x_data)))

        ax.clear()
        ax.plot(x_data, y1_data, label='humidity', color='green')
        ax.plot(x_data, y2_data, label='temperature', color='red')
        if len(x_data) < 100:
            ax.set_xlim(0,100)
        else:
            ax.set_xlim(x_data[len(x_data)-101], x_data[len(x_data)-1])
        ax.set_ylim(-1, 1)

        ax.set_title('Real-Time Sine and Cosine Waves')
        ax.set_xlabel('Time')
        ax.set_ylabel('Value')
        ax.legend()

    ani = animation.FuncAnimation(fig, update, interval=50)
    plt.show()
def update_plot1(frame):
    current_time = time.time()  # زمان فعلی
    x_data1.append(current_time)  # اضافه کردن زمان به محور x
    y_data1.append(np.random.randint(0, 100))  # اضافه کردن مقدار تصادفی به محور y

    ax1.clear()
    ax1.plot(x_data1, y_data1, label='Real-Time Data 1', color='blue')

    # تنظیم محدوده محور x برای نمایش آخرین 10 ثانیه
    if len(x_data1) < 2:
        ax1.set_xlim(current_time - 10, current_time + 1)
    else:
        ax1.set_xlim(x_data1[-1] - 10, x_data1[-1] + 1)

    ax1.set_ylim(0, 100)
    ax1.set_title('Real-Time Plot 1')
    ax1.set_xlabel('Time (seconds)')
    ax1.set_ylabel('Value')
    ax1.legend()
menubar=Menu(window)
option=Menu(menubar,tearoff=0)
option.add_command(label="open")
option.add_command(label="save")
option.add_command(label="exit",command=sys.exit)
menubar.add_cascade(label="option",menu=option)
window.config(menu=menubar)

# ایجاد نمودار اول
fig1, ax1 = plt.subplots()
x_data1, y_data1 = [], []
ani1 = animation.FuncAnimation(fig1, update_plot1, interval=100, cache_frame_data=False)
canvas1 = FigureCanvasTkAgg(fig1, master=window)
canvas1.get_tk_widget().pack(side=TOP, fill=BOTH, expand=True)



window.mainloop()