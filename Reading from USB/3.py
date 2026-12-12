from tkinter import *
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
window = Tk()

# ایجاد پنل عمودی
panlel_1 = PanedWindow(window, bg="black", bd=4, orient=VERTICAL)
panlel_1.pack(fill="both", expand=True)
label_pnl1 = Label(panlel_1, text="")
panlel_1.add(label_pnl1)
button_pnl1 = Button(panlel_1, text="Button in Panel 1").pack()

# ایجاد پنل دوم داخل پنل اول
panlel_2 = PanedWindow(panlel_1, bg="black", bd=4, orient=VERTICAL)
panlel_1.add(panlel_2)
label_pnl2 = Label(panlel_2, text="")
panlel_2.add(label_pnl2)
# ایجاد نمودار در پنل دوم
fig, ax = plt.subplots()
x_data = []
y_data = []

def update(frame):
    x_data.append(len(x_data))
    y_data.append(np.random.randint(0, 100))
    ax.clear()
    ax.plot(x_data, y_data, label='Real-Time Data', color='blue')
    ax.set_xlim(0, max(100, len(x_data)))
    ax.set_ylim(0, 100)
    ax.set_title('Real-Time Plot')
    ax.set_xlabel('Time')
    ax.set_ylabel('Value')
    ax.legend()

ani = animation.FuncAnimation(fig,update,frames=10,interval=1000,cache_frame_data=False)

canvas=FigureCanvasTkAgg(fig,master=panlel_2)
canvas.draw()
panlel_2.add(canvas.get_tk_widget())
window.geometry("400x400")
window.mainloop()