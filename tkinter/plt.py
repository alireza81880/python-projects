import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

# ایجاد داده‌های تصادفی
x = np.linspace(0, 2 * np.pi, 100)
y1 = np.sin(x)
y2 = np.cos(x)

fig, (ax1, ax2) = plt.subplots(2, 1)

def update(frame):
    ax1.clear()
    ax2.clear()

    # بروزرسانی داده‌ها
    x = np.linspace(0, 2 * np.pi, 100)
    y1 = np.sin(x + 0.1 * frame)
    y2 = np.cos(x + 0.1 * frame)

    # رسم نمودارها
    ax1.plot(x, y1, label='sin(x)')
    ax2.plot(x, y2, label='cos(x)')

    # افزودن عنوان و برچسب
    ax1.set_title('')
    ax2.set_title('Cosine Wave')
    ax1.legend()
    ax2.legend()

ani = animation.FuncAnimation(fig, update, frames=100, interval=100)
plt.show()
