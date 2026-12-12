from tkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import time
import sys
# ایجاد پنجره اصلی
window = Tk()
window.title("Real-Time Plot Selector")
window.geometry("800x600")

# تابع برای به‌روزرسانی نمودار اول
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

# تابع برای به‌روزرسانی نمودار دوم
def update_plot2(frame):
    current_time = time.time()  # زمان فعلی
    x_data2.append(current_time)  # اضافه کردن زمان به محور x
    y_data2.append(np.random.randint(0, 100))  # اضافه کردن مقدار تصادفی به محور y

    ax2.clear()
    ax2.plot(x_data2, y_data2, label='Real-Time Data 2', color='green')

    # تنظیم محدوده محور x برای نمایش آخرین 10 ثانیه
    if len(x_data2) < 2:
        ax2.set_xlim(current_time - 10, current_time + 1)
    else:
        ax2.set_xlim(x_data2[-1] - 10, x_data2[-1] + 1)

    ax2.set_ylim(0, 100)
    ax2.set_title('Real-Time Plot 2')
    ax2.set_xlabel('Time (seconds)')
    ax2.set_ylabel('Value')
    ax2.legend()


def select_plot():
    if plot_selection.get() == 1:
        canvas1.draw() 
        canvas2.get_tk_widget().pack_forget()  
        canvas1.get_tk_widget().pack(side=TOP, fill=BOTH, expand=True)  
    elif plot_selection.get() == 2:
        canvas2.draw() 
        canvas1.get_tk_widget().pack_forget()  
        canvas2.get_tk_widget().pack(side=TOP, fill=BOTH, expand=True)  


options_frame = Frame(window, bg="lightgray", bd=4)
options_frame.pack(fill=X, pady=10)


plot_selection = IntVar()
plot_selection.set(1)  

Radiobutton(options_frame, text="Plot 1", variable=plot_selection, value=1, command=select_plot).pack(side=LEFT, padx=10)
Radiobutton(options_frame, text="Plot 2", variable=plot_selection, value=2, command=select_plot).pack(side=LEFT, padx=10)

Button(options_frame, text="Exit", width=15, bd=10, command=sys.exit).pack()
fig1, ax1 = plt.subplots()
x_data1, y_data1 = [], []
ani1 = animation.FuncAnimation(fig1, update_plot1, interval=100, cache_frame_data=False)
canvas1 = FigureCanvasTkAgg(fig1, master=window)
canvas1.get_tk_widget().pack(side=TOP, fill=BOTH, expand=True)

fig2, ax2 = plt.subplots()
x_data2, y_data2 = [], []
ani2 = animation.FuncAnimation(fig2, update_plot2, interval=100, cache_frame_data=False)
canvas2 = FigureCanvasTkAgg(fig2, master=window)
canvas2.get_tk_widget().pack_forget()  

# اجرا کردن حلقه اصلی
window.mainloop()