import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

# ایجاد داده‌های تصادفی
x = np.linspace(0, 2 * np.pi, 100)
y1 = np.sin(x)
y2 = np.cos(x)

fig, ax = plt.subplots()

def update(frame):
    ax.clear()

    # بروزرسانی داده‌ها
    x = np.linspace(0, 2 * np.pi, 100)
    y1 = np.sin(x + 0.1 * frame)
    y2 = np.cos(x + 0.1 * frame)

    # رسم نمودارها
    ax.plot(x, y1, label='sin(x)', color='blue')
    ax.plot(x, y2, label='cos(x)', color='green')

    # افزودن عنوان و برچسب
    ax.set_title('Real-Time Sine and Cosine Waves')
    ax.legend()

ani = animation.FuncAnimation(fig, update, frames=100, interval=100)
plt.show()
