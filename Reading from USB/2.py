from tkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

def f_1():
    x_data = []
    y_data = []

    fig, ax = plt.subplots()
    line, = ax.plot([], [], label='Real-Time Linear Data', color='blue')
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_title('Real-Time Linear Plot')
    ax.set_xlabel('X-axis')
    ax.set_ylabel('Y-axis')
    ax.legend()

    def update(frame):
        x_data.append(len(x_data))
        y_data.append(np.random.randint(0, 100))
        line.set_data(x_data, y_data)
        if len(x_data) < 100:
            ax.set_xlim(0, 100)
        else:
            ax.set_xlim(x_data[len(x_data)-101], x_data[len(x_data)-1])
        ax.set_ylim(0, max(100, max(y_data)+10))

    ani = animation.FuncAnimation(fig, update, frames=100, interval=50)

    # ایجاد یک پنجره جدید برای نمایش نمودار
    new_window = Toplevel(window)
    new_window.title("Real-Time Linear Plot")
    canvas = FigureCanvasTkAgg(fig, master=new_window)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=BOTH, expand=1)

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
            ax.set_xlim(0, 100)
        else:
            ax.set_xlim(x_data[len(x_data)-101], x_data[len(x_data)-1])
        ax.set_ylim(-1, 1)

        ax.set_title('Real-Time Sine and Cosine Waves')
        ax.set_xlabel('Time')
        ax.set_ylabel('Value')
        ax.legend()

    ani = animation.FuncAnimation(fig, update, interval=50)

    # ایجاد یک پنجره جدید برای نمایش نمودار
    new_window = Toplevel(window)
    new_window.title("Real-Time Sine and Cosine Waves")
    canvas = FigureCanvasTkAgg(fig, master=new_window)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=BOTH, expand=1)

window = Tk()
window.title("plt real time")
Button(window, text="real time plot:", width=15, bd=10, bg="green", command=f_1).pack()
Button(window, text="2 nmodar", width=15, bd=10, bg="red", command=plt2).pack()
menubar = Menu(window)
filemenu = Menu(menubar, tearoff=0)
filemenu.add_command(label="real time", command=f_1)
filemenu.add_command(label="2 nmoder", command=plt2)
filemenu.add_command(label="exit", command=window.quit)
menubar.add_cascade(label="Option", menu=filemenu)
window.config(menu=menubar)
window.geometry("400x400")
window.mainloop()
