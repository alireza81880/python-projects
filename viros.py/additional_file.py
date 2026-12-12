import os
import tkinter as tk
from tkinter import simpledialog, messagebox
from datetime import datetime

def create_files(count, drive):
    try:
        # بررسی وجود دیسک
        if not os.path.exists(drive):
            messagebox.showerror("Error", f"Drive {drive} does not exist.")
            return

        print(f"Creating {count} files on drive {drive}...")

        # دریافت تاریخ و زمان فعلی برای اضافه کردن به نام فایل‌ها
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        for j in range(count):
            # ایجاد نام فایل با اضافه کردن تاریخ و زمان
            file_path = os.path.join(drive, f"{j}_{timestamp}.txt")
            with open(file_path, "w") as file:
                file.write("Havked with Zero Team")

        print(f"{count} files created successfully on drive {drive}.")
       # messagebox.showinfo("Success", f"{count} files created successfully on drive {drive}.")

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred while creating files on drive {drive}: {e}")

def main():
    # ایجاد پنجره اصلی
    root = tk.Tk()
    root.title("real time")
    root.state("zoomed")
    #root.withdraw()  # پنجره اصلی را مخفی می‌کند

    # دریافت تعداد فایل‌ها از کاربر
    count_input = simpledialog.askinteger(
        "File Count",
        "akharin damaii k dari balay 100 ra vard kon:",
        minvalue=10,
        maxvalue=1000
    )

    # اگر ورودی خالی بود، عدد پیش‌فرض 10 را در نظر می‌گیرد
    if count_input is None:
        count_input = 10
    elif count_input < 10 or count_input > 1000:
        count_input = 10

    # انتخاب دیسک
    drives = ["D:", "E:", "F:"]  # لیست دیسک‌ها (می‌توانید آن را تغییر دهید)
    drive = None
    for d in drives:
        if os.path.exists(d):
            drive = d
            break

    if drive is None:
        messagebox.showerror("Error", "No valid drive found.")
        return

    # اجرای فرآیند ایجاد فایل‌ها بدون تأیید
    create_files(count_input, drive)

if __name__ == "__main__":
    main()