import random
import tkinter as tk
from tkinter import ttk
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import numpy as np
import cv2
from PIL import Image, ImageTk
from datetime import datetime

# تنظیمات فونت و استایل نمودارها
plt.rcParams.update({
    'font.family': 'Arial',
    'font.size': 10,  # افزایش اندازه فونت
    'axes.titlesize': 12,  # افزایش اندازه عنوان
    'axes.labelsize': 10,  # افزایش اندازه برچسب‌ها
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'axes.facecolor': '#7D7D7D',  # پس‌زمینه سفید
    'figure.facecolor': '#7D7D7D'  # پس‌زمینه سفید
})

class SatelliteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ENTA Team SAT2 - CMCP")
        self.setup_window()
        self.setup_menu()
        self.setup_main_frame()
        self.setup_logo()
        self.setup_plots()
        self.setup_3d_plot()
        self.setup_camera()
        self.setup_info_frame()
        self.start_simulation()

    def setup_window(self):
        # تنظیم اندازه پنجره برای لپتاپ
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        window_width = int(screen_width * 0.9)
        window_height = int(screen_height * 0.9)
        self.root.geometry(f"{window_width}x{window_height}+{int((screen_width-window_width)/2)}+{int((screen_height-window_height)/2)}")
        self.root.configure(bg="#003366")  # رنگ پس‌زمینه سفید

    def setup_menu(self):
        # ایجاد منو
        menu_bar = tk.Menu(self.root)
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Exit", command=self.root.quit)
        menu_bar.add_cascade(label="File", menu=file_menu)
        self.root.config(menu=menu_bar)

    def setup_main_frame(self):
        # تنظیم وزن ستون‌ها برای پر کردن صفحه
        self.frm_main = tk.Frame(self.root, bg="#003366")  # رنگ پس‌زمینه سفید
        self.frm_main.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        self.frm_main.grid_columnconfigure(0, weight=1)  # دوربین
        self.frm_main.grid_columnconfigure(1, weight=1)  # نمودارها
        self.frm_main.grid_columnconfigure(2, weight=3)  # نمودار 3 بعدی

    def setup_logo(self):
        # لوگو (سمت راست بالا)
        try:
            logo = Image.open("logo.png")
            logo = logo.resize((100, 100), Image.Resampling.LANCZOS)
            logo = ImageTk.PhotoImage(logo)
            lbl_logo = tk.Label(self.root, image=logo, bg="#FFFFFF")
            lbl_logo.image = logo
            lbl_logo.place(relx=1.0, rely=0, anchor="ne")
        except Exception as e:
            print(f"Error loading logo: {e}")

    def setup_plots(self):
        # ایجاد نمودارها
        self.temp_data = []
        self.pressure_data = []
        self.altitude_data = []

        self.fig_temp, self.ax1, self.temp_line = self.create_dynamic_plot("Temperature", "T (°C)", '#FF0000', (0, 50))  # قرمز پررنگ
        self.fig_pressure, self.ax2, self.pressure_line = self.create_dynamic_plot("Pressure", "P (hPa)", '#0000FF', (900, 1100))  # آبی پررنگ
        self.fig_altitude, self.ax3, self.altitude_line = self.create_dynamic_plot("Altitude", "A (m)", '#00FF00', (0, 400))  # سبز پررنگ

        self.canvas_temp = FigureCanvasTkAgg(self.fig_temp, master=self.frm_main)
        self.canvas_temp.get_tk_widget().grid(row=0, column=1, padx=5, pady=5, sticky="nsew")

        self.canvas_pressure = FigureCanvasTkAgg(self.fig_pressure, master=self.frm_main)
        self.canvas_pressure.get_tk_widget().grid(row=1, column=1, padx=5, pady=5, sticky="nsew")

        self.canvas_altitude = FigureCanvasTkAgg(self.fig_altitude, master=self.frm_main)
        self.canvas_altitude.get_tk_widget().grid(row=2, column=1, padx=5, pady=5, sticky="nsew")

    def create_dynamic_plot(self, title, ylabel, color, ylim):
        fig, ax = plt.subplots(figsize=(5, 2), facecolor="#FFFFFF", dpi=100)
        line, = ax.plot([], [], lw=3, color=color)  # ضخامت خطوط افزایش یافته
        ax.set_title(title, color="#000000", fontsize=12)  # متن سیاه و اندازه فونت افزایش یافته
        ax.set_xlabel("Time (s)", color="#000000", fontsize=10)  # متن سیاه و اندازه فونت افزایش یافته
        ax.set_ylabel(ylabel, color="#000000", fontsize=10)  # متن سیاه و اندازه فونت افزایش یافته
        ax.set_xlim(0, 30)
        ax.set_ylim(ylim)
        ax.tick_params(colors="#000000", labelsize=10)  # متن سیاه و اندازه فونت افزایش یافته
        ax.grid(color='lightgray', linestyle='--', linewidth=0.5)
        plt.tight_layout()
        return fig, ax, line

    def setup_3d_plot(self):
        # ایجاد نمودار 3 بعدی
        self.fig_3d = plt.figure(figsize=(12, 8), facecolor="#FFFFFF", dpi=100)
        self.ax_3d = self.fig_3d.add_subplot(111, projection='3d')
        self.x_positions, self.y_positions, self.z_positions, self.vertical_lines = [], [], [], []

        self.canvas_3d = FigureCanvasTkAgg(self.fig_3d, master=self.frm_main)
        self.canvas_3d.get_tk_widget().grid(row=0, column=2, rowspan=3, padx=5, pady=5, sticky="nsew")

    def setup_camera(self):
        # راه‌اندازی دوربین
        try:
            self.cap = cv2.VideoCapture(0)
            self.update_camera()
        except Exception as e:
            print(f"دوربین یافت نشد: {e}")

    def update_camera(self):
        ret, frame = self.cap.read()
        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            img = img.resize((400, 300))
            photo = ImageTk.PhotoImage(image=img)

            self.lbl_camera = tk.Label(self.frm_main, image=photo)
            self.lbl_camera.image = photo
            self.lbl_camera.grid(row=0, column=0, rowspan=3, padx=5, pady=5, sticky="nsew")

        self.root.after(500, self.update_camera)

    def setup_info_frame(self):
        # ایجاد فریم برای نمایش اطلاعات
        self.frm_info = tk.Frame(self.frm_main, bg="#C5E1A5", bd=2, relief=tk.RIDGE)
        self.frm_info.grid(row=3, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")

        # متغیرهای استرینگ برای نمایش اطلاعات
        self.var_mission_time = tk.StringVar(value="00:00:00")
        self.var_satellite_status = tk.StringVar(value="STANDBY")
        self.var_battery_level = tk.StringVar(value="100%")
        self.var_temperature = tk.StringVar(value="25°C")
        self.var_altitude = tk.StringVar(value="300 m")
        self.var_gps_coords = tk.StringVar(value=f"LAT: {25.15649032} LON: {5.697443008}")

        # ایجاد برچسب‌های اطلاعاتی
        self.create_info_label(self.frm_info, "Mission Time:", self.var_mission_time, 0, 0)
        self.create_info_label(self.frm_info, "Satellite Status:", self.var_satellite_status, 0, 2)
        self.create_info_label(self.frm_info, "Battery Level:", self.var_battery_level, 0, 4)
        self.create_info_label(self.frm_info, "Temperature:", self.var_temperature, 1, 0)
        self.create_info_label(self.frm_info, "Altitude:", self.var_altitude, 1, 2)
        self.create_info_label(self.frm_info, "GPS Coordinates:", self.var_gps_coords, 1, 4)

        # راه‌اندازی به‌روزرسانی اطلاعات
        self.update_mission_info()

    def create_info_label(self, master, text, textvariable, row, column):
        label_text = tk.Label(master, text=text, bg="#FFFFFF", font=("Arial", 10, "bold"), fg="#000000")  # متن سیاه
        label_text.grid(row=row, column=column, padx=5, pady=2, sticky="w")
        label_value = tk.Label(master, textvariable=textvariable, bg="#FFFFFF", font=("Arial", 10), fg="#000000")  # متن سیاه
        label_value.grid(row=row, column=column+1, padx=5, pady=2, sticky="w")

    def update_mission_info(self):
        current_time = datetime.now().strftime("%H:%M:%S")
        self.var_mission_time.set(current_time)
        self.var_temperature.set(f"{self.temp_data[-1] if self.temp_data else 25}°C")
        self.var_altitude.set(f"{self.altitude_data[-1] if self.altitude_data else 300} m")
        self.root.after(1000, self.update_mission_info)

    def start_simulation(self):
        self.simulate_sensor_data()
        self.update_3d_plot()

    def simulate_sensor_data(self):
        temp = 25 + random.uniform(-1, 1)
        pressure = 1000 + random.uniform(-10, 10)
        altitude = 300 + random.uniform(-5, 5)
        self.update_plots(temp, pressure, altitude)
        self.root.after(1000, self.simulate_sensor_data)

    def update_plots(self, temp, pressure, altitude):
        self.temp_data.append(temp)
        self.pressure_data.append(pressure)
        self.altitude_data.append(altitude)

        if len(self.temp_data) > 30:
            self.temp_data.pop(0)
            self.pressure_data.pop(0)
            self.altitude_data.pop(0)

        self.temp_line.set_data(np.linspace(0, len(self.temp_data) * 0.1, len(self.temp_data)), self.temp_data)
        self.pressure_line.set_data(np.linspace(0, len(self.pressure_data) * 0.1, len(self.pressure_data)), self.pressure_data)
        self.altitude_line.set_data(np.linspace(0, len(self.altitude_data) * 0.1, len(self.altitude_data)), self.altitude_data)

        for ax in [self.ax1, self.ax2, self.ax3]:
            ax.relim()
            ax.autoscale_view()

        self.canvas_temp.draw_idle()
        self.canvas_pressure.draw_idle()
        self.canvas_altitude.draw_idle()

    def update_3d_plot(self):
        t = len(self.z_positions) * 0.1
        if t <= 120:
            x = 5.697443008 * 0.5 * t + random.uniform(-5, 5)
            y = 25.15649032 * 0.5 * t + random.uniform(-5, 5)
            z = 300 + 0.5 * -9.8 * t**2

            self.x_positions.append(x)
            self.y_positions.append(y)
            self.z_positions.append(z)
            self.vertical_lines.append((x, y, z))

            self.ax_3d.clear()
            self.create_earth(self.ax_3d)

            if len(self.vertical_lines) > 10:
                self.vertical_lines.pop(0)

            for line in self.vertical_lines:
                x_line, y_line, z_line = line
                self.ax_3d.plot([x_line, x_line], [y_line, y_line], [0, z_line], c='#FFD93D', linestyle='--', alpha=0.7)  # زرد پررنگ

            self.ax_3d.plot(self.x_positions, self.y_positions, self.z_positions, c='#4D96FF', label='Trajectory')  # آبی پررنگ
            self.ax_3d.scatter(x, y, z, c='#FF6B6B', s=50, label='Current Position')  # قرمز پررنگ

            self.ax_3d.set_xlim(-5.697443008 * 100, 5.697443008 * 100)
            self.ax_3d.set_ylim(-25.15649032 * 100, 25.15649032 * 100)
            self.ax_3d.set_zlim(0, 400)

            self.ax_3d.set_title("3D Trajectory", color="#000000", fontsize=12)  # متن سیاه و اندازه فونت افزایش یافته
            self.ax_3d.set_xlabel("X (Longitude)", color="#000000", fontsize=10)  # متن سیاه و اندازه فونت افزایش یافته
            self.ax_3d.set_ylabel("Y (Latitude)", color="#000000", fontsize=10)  # متن سیاه و اندازه فونت افزایش یافته
            self.ax_3d.set_zlabel("Z (Altitude)", color="#000000", fontsize=10)  # متن سیاه و اندازه فونت افزایش یافته

            self.canvas_3d.draw()

        if t < 120:
            self.root.after(2000, self.update_3d_plot)

    def create_earth(self, ax, radius=100):
        u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
        x = radius * np.cos(u) * np.sin(v)
        y = radius * np.sin(u) * np.sin(v)
        z = radius * np.cos(v)
        ax.plot_surface(x, y, z, color="lightblue", alpha=0.6)

# اجرای برنامه
if __name__ == "__main__":
    root = tk.Tk()
    app = SatelliteApp(root)
    root.mainloop()