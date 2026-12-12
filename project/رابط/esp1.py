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
import socket
import threading
import json

# تنظیمات فونت و استایل نمودارها
plt.rcParams.update({
    'font.family': 'Arial',
    'font.size': 10,
    'axes.titlesize': 12,
    'axes.labelsize': 10,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'axes.facecolor': '#7D7D7D',
    'figure.facecolor': '#7D7D7D'
})

class SatelliteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ENTA Team SAT2 - CMCP")
        
        # ذخیره داده‌های قبلی
        self.last_received_data = {
            "latitude": 25.15649032,
            "longitude": 5.697443008,
            "altitude": 300,
            "temp": 0,
            "pressure": 0,
            "x": 0,
            "y": 0,
            "z": 300
        }
        self.last_frame = None
        self.frame_buffer = {}

        # تنظیمات اولیه
        self.setup_window()
        self.setup_menu()
        self.setup_main_frame()
        self.setup_logo()
        self.setup_plots()
        self.setup_3d_plot()
        self.setup_camera()
        self.setup_info_frame()

        # شروع شبیه‌سازی
        self.start_simulation()

    def setup_window(self):
        # تنظیم اندازه پنجره برای لپتاپ
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        window_width = int(screen_width * 0.9)
        window_height = int(screen_height * 0.9)
        self.root.geometry(f"{window_width}x{window_height}+{int((screen_width-window_width)/2)}+{int((screen_height-window_height)/2)}")
        self.root.configure(bg="#003366")

    def setup_menu(self):
        # ایجاد منو
        menu_bar = tk.Menu(self.root)
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Exit", command=self.root.quit)
        menu_bar.add_cascade(label="File", menu=file_menu)
        self.root.config(menu=menu_bar)

    def setup_main_frame(self):
        # تنظیم وزن ستون‌ها و ردیف‌ها برای پر کردن صفحه
        self.frm_main = tk.Frame(self.root, bg="#003366")
        self.frm_main.grid(row=0, column=0, sticky="nsew")

        # تنظیم وزن ستون‌ها
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        # تنظیم وزن ستون‌ها و ردیف‌ها در فریم اصلی
        self.frm_main.grid_columnconfigure(0, weight=1)  # دوربین
        self.frm_main.grid_columnconfigure(1, weight=1)  # نمودارها
        self.frm_main.grid_columnconfigure(2, weight=3)  # نمودار 3 بعدی
        self.frm_main.grid_rowconfigure(0, weight=1)  # ردیف اول
        self.frm_main.grid_rowconfigure(1, weight=1)  # ردیف دوم
        self.frm_main.grid_rowconfigure(2, weight=1)  # ردیف سوم
        self.frm_main.grid_rowconfigure(3, weight=1)  # ردیف چهارم (اطلاعات)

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
        # ایجاد نمودارها با مقادیر پیش‌فرض صفر
        self.temp_data = [0] * 30
        self.pressure_data = [0] * 30
        self.altitude_data = [0] * 30

        self.fig_temp, self.ax1, self.temp_line = self.create_dynamic_plot("Temperature", "T (°C)", '#FF0000', (0, 50))
        self.fig_pressure, self.ax2, self.pressure_line = self.create_dynamic_plot("Pressure", "P (hPa)", '#0000FF', (900, 1100))
        self.fig_altitude, self.ax3, self.altitude_line = self.create_dynamic_plot("Altitude", "A (m)", '#00FF00', (0, 400))

        self.canvas_temp = FigureCanvasTkAgg(self.fig_temp, master=self.frm_main)
        self.canvas_temp.get_tk_widget().grid(row=0, column=1, padx=5, pady=5, sticky="nsew")

        self.canvas_pressure = FigureCanvasTkAgg(self.fig_pressure, master=self.frm_main)
        self.canvas_pressure.get_tk_widget().grid(row=1, column=1, padx=5, pady=5, sticky="nsew")

        self.canvas_altitude = FigureCanvasTkAgg(self.fig_altitude, master=self.frm_main)
        self.canvas_altitude.get_tk_widget().grid(row=2, column=1, padx=5, pady=5, sticky="nsew")

    def create_dynamic_plot(self, title, ylabel, color, ylim):
        fig, ax = plt.subplots(figsize=(5, 2), facecolor="#FFFFFF", dpi=100)
        line, = ax.plot([], [], lw=3, color=color)
        ax.set_title(title, color="#000000", fontsize=12)
        ax.set_xlabel("Time (s)", color="#000000", fontsize=10)
        ax.set_ylabel(ylabel, color="#000000", fontsize=10)
        ax.set_xlim(0, 30)
        ax.set_ylim(ylim)
        ax.tick_params(colors="#000000", labelsize=10)
        ax.grid(color='lightgray', linestyle='--', linewidth=0.5)
        plt.tight_layout()
        return fig, ax, line

    def setup_3d_plot(self):
        # ایجاد نمودار 3 بعدی با ارتفاع پیش‌فرض 300 متر
        self.fig_3d = plt.figure(figsize=(12, 8), facecolor="#FFFFFF", dpi=100)
        self.ax_3d = self.fig_3d.add_subplot(111, projection='3d')
        self.x_positions, self.y_positions, self.z_positions, self.vertical_lines = [0], [0], [300], []

        self.canvas_3d = FigureCanvasTkAgg(self.fig_3d, master=self.frm_main)
        self.canvas_3d.get_tk_widget().grid(row=0, column=2, rowspan=3, padx=5, pady=5, sticky="nsew")

    def setup_camera(self):
        # ایجاد یک تصویر مشکی به عنوان پیش‌فرض
        self.black_image = Image.new("RGB", (400, 300), "black")
        self.black_photo = ImageTk.PhotoImage(image=self.black_image)

        # راه‌اندازی دوربین یا نمایش تصویر مشکی
        try:
            self.cap = cv2.VideoCapture(0)
            self.update_camera()
        except Exception as e:
            print(f"دوربین یافت نشد: {e}")
            self.lbl_camera = tk.Label(self.frm_main, image=self.black_photo)
            self.lbl_camera.image = self.black_photo
            self.lbl_camera.grid(row=0, column=0, rowspan=3, padx=5, pady=5, sticky="nsew")

    def update_camera(self):
        if self.last_frame is not None:
            frame = self.last_frame
            frame = cv2.resize(frame, (400, 300))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)
            photo = ImageTk.PhotoImage(image=img)

            self.lbl_camera = tk.Label(self.frm_main, image=photo)
            self.lbl_camera.image = photo
            self.lbl_camera.grid(row=0, column=0, rowspan=3, padx=5, pady=5, sticky="nsew")
        else:
            # اگر هیچ فریمی دریافت نشد، تصویر مشکی نمایش داده شود
            self.lbl_camera = tk.Label(self.frm_main, image=self.black_photo)
            self.lbl_camera.image = self.black_photo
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
        self.var_temperature = tk.StringVar(value="0°C")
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
        label_text = tk.Label(master, text=text, bg="#FFFFFF", font=("Arial", 10, "bold"), fg="#000000")
        label_text.grid(row=row, column=column, padx=5, pady=2, sticky="w")
        label_value = tk.Label(master, textvariable=textvariable, bg="#FFFFFF", font=("Arial", 10), fg="#000000")
        label_value.grid(row=row, column=column+1, padx=5, pady=2, sticky="w")

    def update_mission_info(self):
        current_time = datetime.now().strftime("%H:%M:%S")
        self.var_mission_time.set(current_time)
        self.var_temperature.set(f"{self.last_received_data.get('temp', 0)}°C")
        self.var_altitude.set(f"{self.last_received_data.get('altitude', 300)} m")
        self.var_gps_coords.set(f"LAT: {self.last_received_data.get('latitude', 25.15649032)} LON: {self.last_received_data.get('longitude', 5.697443008)}")
        self.root.after(1000, self.update_mission_info)

    def start_simulation(self):
        # شروع دریافت داده‌ها در یک نخ جداگانه
        threading.Thread(target=self.receive_data, daemon=True).start()

        # شروع به‌روزرسانی نمودارها
        self.update_3d_plot()
        self.update_plots_automatically()

    def update_plots_automatically(self):
        self.update_plots(self.last_received_data.get('temp', 0),
                          self.last_received_data.get('pressure', 0),
                          self.last_received_data.get('altitude', 300))
        self.root.after(1000, self.update_plots_automatically)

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
        if len(self.z_positions) > 0:
            # پاک کردن نمودار
            self.ax_3d.clear()

            # رسم تمام خطوط عمودی قبلی
            for line in self.vertical_lines:
                x_line, y_line, z_line = line
                self.ax_3d.plot([x_line, x_line], [y_line, y_line], [0, z_line], c='#FFD93D', linestyle='--', alpha=0.7)

            # رسم مسیر حرکت در هوا
            self.ax_3d.plot(self.x_positions, self.y_positions, self.z_positions, c='#4D96FF', label='Trajectory')

            # رسم موقعیت فعلی
            self.ax_3d.scatter(self.x_positions[-1], self.y_positions[-1], self.z_positions[-1], c='#FF6B6B', s=50, label='Current Position')

            # تنظیم محدوده‌های محورها بر اساس داده‌ها
            self.ax_3d.set_xlim(min(self.x_positions) - 1, max(self.x_positions) + 1)
            self.ax_3d.set_ylim(min(self.y_positions) - 1, max(self.y_positions) + 1)
            self.ax_3d.set_zlim(min(self.z_positions) - 1, max(self.z_positions) + 1)

            self.ax_3d.set_title("3D Trajectory", color="#000000", fontsize=12)
            self.ax_3d.set_xlabel("X (Longitude)", color="#000000", fontsize=10)
            self.ax_3d.set_ylabel("Y (Latitude)", color="#000000", fontsize=10)
            self.ax_3d.set_zlabel("Z (Altitude)", color="#000000", fontsize=10)

            self.canvas_3d.draw()

        self.root.after(500, self.update_3d_plot)

    def receive_data(self):
        # تنظیمات سوکت
        HOST = '0.0.0.0'  # آدرس IP سرور
        PORT = 12345      # پورت سرور

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((HOST, PORT))
            s.listen()
            print(f"Listening on {HOST}:{PORT}...")
            conn, addr = s.accept()
            with conn:
                print(f"Connected by {addr}")
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    try:
                        # پردازش داده‌های دریافتی
                        received_data = json.loads(data.decode('utf-8'))

                        # به‌روزرسانی داده‌های قبلی
                        self.last_received_data.update(received_data)

                        # به‌روزرسانی موقعیت‌ها برای نمودار 3 بعدی
                        self.x_positions.append(received_data.get('x', 0))
                        self.y_positions.append(received_data.get('y', 0))
                        self.z_positions.append(received_data.get('z', 300))

                        # دریافت فریم تصویر
                        frame_data = received_data.get('frame', None)
                        if frame_data:
                            packet_index = received_data.get('packet_index', 0)
                            total_packets = received_data.get('total_packets', 1)

                            # ذخیره پکت در بافر
                            if packet_index not in self.frame_buffer:
                                self.frame_buffer[packet_index] = frame_data

                            # اگر تمام پکت‌ها دریافت شدند، عکس را بازسازی کن
                            if len(self.frame_buffer) == total_packets:
                                # جمع‌آوری تمام پکت‌ها
                                full_frame = b"".join([self.frame_buffer[i] for i in sorted(self.frame_buffer.keys())])
                                # بازسازی عکس
                                self.last_frame = cv2.imdecode(np.frombuffer(full_frame, dtype=np.uint8), cv2.IMREAD_COLOR)
                                # پاک کردن بافر برای عکس بعدی
                                self.frame_buffer.clear()
                    except json.JSONDecodeError:
                        print("Invalid JSON data received.")

# اجرای برنامه
if __name__ == "__main__":
    root = tk.Tk()
    app = SatelliteApp(root)
    root.mainloop()