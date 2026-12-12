import tkinter as tk
from tkinter import ttk
import random
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageTk

def update_data():
    try:
        if not root.winfo_exists():  # بررسی باز بودن پنجره
            return

        # Generate random data
        latitude = round(random.uniform(5.6, 5.7), 8)
        longitude = round(random.uniform(25.1, 25.2), 8)
        temperature = round(random.uniform(20, 40), 2)
        pressure = round(random.uniform(900, 1100), 2)
        altitude = random.randint(0, 1000)
        radiation = round(random.uniform(1000, 1200), 2)
        battery = round(random.uniform(7.0, 8.0), 2)
        autonomy = random.randint(80, 100)

        # Update labels with new data
        gps_latitude_label.config(text=f"GPS Latitude (decimal degrees): {latitude}")
        gps_longitude_label.config(text=f"GPS Longitude (decimal degrees): {longitude}")
        temperature_label.config(text=f"Temperature (°C): {temperature}")
        pressure_label.config(text=f"Pressure (kPa): {pressure}")
        altitude_label.config(text=f"Altitude (meters): {altitude}")
        radiation_label.config(text=f"Radiation intensity (W/m²): {radiation}")
        battery_label.config(text=f"Battery voltage (V): {battery}")
        autonomy_label.config(text=f"Autonomy (%): {autonomy}")

        # Update the plots
        update_temperature_plot(temperature)
        update_pressure_plot(pressure)

        # Schedule the next update
        root.after(1000, update_data)  # Update every second
    except Exception as e:
        print(f"An error occurred: {e}")

def update_temperature_plot(temperature):
    # Clear the previous plot
    ax1.clear()

    # Plot temperature
    ax1.plot(temperature_data, label='Temperature (°C)', color='red')
    ax1.set_xlabel('Time (seconds)')
    ax1.set_ylabel('Temperature (°C)')
    ax1.set_title('Temperature over Time')
    ax1.legend()

    # Append new data
    temperature_data.append(temperature)

    # Keep the data list to a reasonable size
    if len(temperature_data) > 50:
        temperature_data.pop(0)

    # Redraw the canvas
    canvas1.draw()

def update_pressure_plot(pressure):
    # Clear the previous plot
    ax2.clear()

    # Plot pressure
    ax2.plot(pressure_data, label='Pressure (kPa)', color='blue')
    ax2.set_xlabel('Time (seconds)')
    ax2.set_ylabel('Pressure (kPa)')
    ax2.set_title('Pressure over Time')
    ax2.legend()

    # Append new data
    pressure_data.append(pressure)

    # Keep the data list to a reasonable size
    if len(pressure_data) > 50:
        pressure_data.pop(0)

    # Redraw the canvas
    canvas2.draw()

def on_closing():
    root.destroy()  # بستن پنجره
    root.quit()     # توقف حلقه اصلی

# Create the main window
root = tk.Tk()
root.title("ENTA Team SAT2 - CMCP")

# Create and place labels
gps_latitude_label = ttk.Label(root, text="GPS Latitude (decimal degrees): --")
gps_latitude_label.grid(row=0, column=0, sticky="w")

gps_longitude_label = ttk.Label(root, text="GPS Longitude (decimal degrees): --")
gps_longitude_label.grid(row=1, column=0, sticky="w")

temperature_label = ttk.Label(root, text="Temperature (°C): --")
temperature_label.grid(row=2, column=0, sticky="w")

pressure_label = ttk.Label(root, text="Pressure (kPa): --")
pressure_label.grid(row=3, column=0, sticky="w")

altitude_label = ttk.Label(root, text="Altitude (meters): --")
altitude_label.grid(row=4, column=0, sticky="w")

radiation_label = ttk.Label(root, text="Radiation intensity (W/m²): --")
radiation_label.grid(row=5, column=0, sticky="w")

battery_label = ttk.Label(root, text="Battery voltage (V): --")
battery_label.grid(row=6, column=0, sticky="w")

autonomy_label = ttk.Label(root, text="Autonomy (%): --")
autonomy_label.grid(row=7, column=0, sticky="w")

# Load and display location image
location_image = Image.open("r.jpg")  # Replace with your image file
location_image = location_image.resize((200, 200), Image.Resampling.LANCZOS)
location_photo = ImageTk.PhotoImage(location_image)
location_label = ttk.Label(root, image=location_photo)
location_label.grid(row=0, column=2, rowspan=8, padx=10, pady=10)

# Create a matplotlib figure for temperature
fig1, ax1 = plt.subplots()
canvas1 = FigureCanvasTkAgg(fig1, master=root)
canvas1.get_tk_widget().grid(row=0, column=1, rowspan=4, padx=10, pady=10)

# Create a matplotlib figure for pressure
fig2, ax2 = plt.subplots()
canvas2 = FigureCanvasTkAgg(fig2, master=root)
canvas2.get_tk_widget().grid(row=4, column=1, rowspan=4, padx=10, pady=10)

# Initialize data lists
temperature_data = []
pressure_data = []

# Start the data update loop
root.after(1000, update_data)  # Start updates after 1 second

# Handle window closing
root.protocol("WM_DELETE_WINDOW", on_closing)

# Start the main loop
root.mainloop()