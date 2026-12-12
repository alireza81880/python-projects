from tkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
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
window = Tk()

# ایجاد پنل عمودی
panlel_1 = PanedWindow(window, bg="black", bd=4, orient=VERTICAL)
panlel_1.pack(fill="both", expand=True)
label_pnl1 = Label(panlel_1, text="")
panlel_1.add(label_pnl1)
button_pnl1 = Button(panlel_1, text="exit",width=15,bd=10,command=window.quit)
button_pnl1.pack()
button_pnl1 = Button(panlel_1, text="2 nmodar",width=15,bd=10,command=plt2).pack()
# ایجاد پنل دوم داخل پنل اول
panlel_2 = PanedWindow(panlel_1, bg="black", bd=4, orient=VERTICAL)
panlel_1.add(panlel_2)
label_pnl2 = Label(panlel_2, text="")
panlel_2.add(label_pnl2)
# ایجاد نمودار در پنل دوم
fig1, ax1 = plt.subplots()
x_data = []
y_data = []

def update(frame):
    x_data.append(len(x_data))
    y_data.append(np.random.randint(0, 100))
    ax1.clear()
    ax1.plot(x_data, y_data, label='Real-Time Data', color='blue')
    ax1.set_xlim(0, max(100, len(x_data)))
    ax1.set_ylim(0, 100)
    ax1.set_title('Real-Time Plot')
    ax1.set_xlabel('Time')
    ax1.set_ylabel('Value')
    ax1.legend()

ani = animation.FuncAnimation(fig1,update,frames=10,interval=1000,cache_frame_data=False)

canvas=FigureCanvasTkAgg(fig1,master=panlel_2)
canvas.draw()
panlel_2.add(canvas.get_tk_widget())
window.geometry("800x600")
window.mainloop()
