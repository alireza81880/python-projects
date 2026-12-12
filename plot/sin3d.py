import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

# ایجاد داده‌های نمونه
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
x, y = np.meshgrid(x, y)
z = np.sin(np.sqrt(x**2 + y**2))

# ایجاد شکل سه‌بعدی
fig = plt.figure()
ax = fig.add_subplot(1,1,1, projection='3d')

# رسم نمودار کانتور سه‌بعدی
ax.contour3D(x, y, z, 50, cmap='viridis')

# افزودن عنوان و برچسب‌ها
ax.set_title('نمودار کانتور سه‌بعدی')
ax.set_xlabel('محور X')
ax.set_ylabel('محور Y')
ax.set_zlabel('محور Z')
plt.show()


