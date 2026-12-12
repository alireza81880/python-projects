import matplotlib.pyplot as plt
import numpy as np

# داده‌ها
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.tan(x)

# ایجاد گرید 2×2
fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(10, 8))

# نمودار اول
axes[0, 0].plot(x, y1, label='sin(x)', color='blue')
axes[0, 0].set_title('Sine Wave')
axes[0, 0].legend()

# نمودار دوم
axes[0, 1].plot(x, y2, label='cos(x)', color='red')
axes[0, 1].set_title('Cosine Wave')
axes[0, 1].legend()

# نمودار سوم
axes[1, 0].plot(x, y3, label='tan(x)', color='green')
axes[1, 0].set_title('Tangent Wave')
axes[1, 0].legend()

# نمودار چهارم (نمودار خالی)
axes[1, 1].set_title('Empty Plot')

# تنظیمات پنجره
plt.tight_layout()
plt.show()