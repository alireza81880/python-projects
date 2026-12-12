import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

# ایجاد شکل و محورها
fig, ax = plt.subplots()
xdata, ydata = [], []
ln, = plt.plot([], [], 'b-', animated=True)

# تابع اولیه سازی
def init():
    ax.set_xlim(0, 2*np.pi)
    ax.set_ylim(-1, 1)
    return ln,

# تابع به‌روزرسانی داده‌ها
def update(frame):
    xdata.append(frame)
    ydata.append(np.sin(frame))
    ln.set_data(xdata, ydata)
    return ln,

# ایجاد انیمیشن
ani = animation.FuncAnimation(fig, update, frames=np.linspace(0, 2*np.pi, 128),init_func=init, blit=True)

plt.show()
