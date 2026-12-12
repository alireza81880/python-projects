import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

# ایجاد داده‌های اولیه
x = np.arange(0, 101)
y = np.random.randint(0, 100, size=101)

fig, ax = plt.subplots()

def update(frame):
    ax.clear()

    # بروزرسانی داده‌ها
    y = np.random.randint(0, 100, size=101)

    # رسم نمودار
    ax.plot(x, y, label='Real-Time Linear Data', color='blue')

    # افزودن عنوان و برچسب محورها
    ax.set_title('Real-Time Linear Plot from 0 to 100')
    ax.set_xlabel('X-axis')
    ax.set_ylabel('Y-axis')
    ax.legend()

# تنظیم سرعت انیمیشن به هر 500 میلی‌ثانیه
ani = animation.FuncAnimation(fig, update, frames=100, interval=1000)
plt.show()
