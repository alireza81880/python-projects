import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

def convert_to_excel():
    input_file = input_entry.get()
    output_file = output_entry.get()
    delimiter = delimiter_var.get()
    
    if not input_file or not output_file:
        messagebox.showerror("خطا", "لطفا هر دو فایل ورودی و خروجی را مشخص کنید")
        return
    
    try:
        # خواندن فایل متنی با جداکننده مشخص
        df = pd.read_csv(input_file, delimiter=delimiter, encoding='utf-8')
        
        # ذخیره به صورت اکسل
        df.to_excel(output_file, index=False)
        messagebox.showinfo("موفقیت", f"فایل با موفقیت تبدیل شد!\n{output_file}")
    
    except Exception as e:
        messagebox.showerror("خطا", f"خطا در پردازش فایل:\n{str(e)}")

def browse_input():
    file = filedialog.askopenfilename(
        title="فایل متنی را انتخاب کنید",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    input_entry.delete(0, tk.END)
    input_entry.insert(0, file)

def browse_output():
    file = filedialog.asksaveasfilename(
        title="ذخیره فایل اکسل",
        defaultextension=".xlsx",
        filetypes=[("Excel Files", "*.xlsx"), ("All Files", "*.*")]
    )
    output_entry.delete(0, tk.END)
    output_entry.insert(0, file)

# ایجاد پنجره اصلی
root = tk.Tk()
root.title("تبدیل متن به اکسل")
root.geometry("500x300")

# قاب ورودی
input_frame = ttk.LabelFrame(root, text="فایل ورودی (متنی)")
input_frame.pack(padx=10, pady=5, fill="x")

input_entry = ttk.Entry(input_frame, width=50)
input_entry.pack(side="left", padx=5, pady=5, fill="x", expand=True)

ttk.Button(input_frame, text="مرور...", command=browse_input).pack(side="right", padx=5, pady=5)

# قاب خروجی
output_frame = ttk.LabelFrame(root, text="فایل خروجی (اکسل)")
output_frame.pack(padx=10, pady=5, fill="x")

output_entry = ttk.Entry(output_frame, width=50)
output_entry.pack(side="left", padx=5, pady=5, fill="x", expand=True)

ttk.Button(output_frame, text="مرور...", command=browse_output).pack(side="right", padx=5, pady=5)

# انتخاب جداکننده
delimiter_frame = ttk.LabelFrame(root, text="نوع جداکننده")
delimiter_frame.pack(padx=10, pady=5, fill="x")

delimiter_var = tk.StringVar(value=",")

ttk.Radiobutton(delimiter_frame, text="ویرگول (CSV)", variable=delimiter_var, value=",").pack(anchor="w", padx=5, pady=2)
ttk.Radiobutton(delimiter_frame, text="تب (TSV)", variable=delimiter_var, value="\t").pack(anchor="w", padx=5, pady=2)
ttk.Radiobutton(delimiter_frame, text="نقطه‌ویرگول", variable=delimiter_var, value=";").pack(anchor="w", padx=5, pady=2)
ttk.Radiobutton(delimiter_frame, text="سفارشی", variable=delimiter_var, value="custom").pack(anchor="w", padx=5, pady=2)

custom_delimiter = ttk.Entry(delimiter_frame, width=5)
custom_delimiter.pack(side="right", padx=5, pady=2)
custom_delimiter.insert(0, "|")

# دکمه تبدیل
convert_btn = ttk.Button(root, text="تبدیل به اکسل", command=convert_to_excel)
convert_btn.pack(pady=20)

def update_delimiter(*args):
    if delimiter_var.get() == "custom":
        delimiter_var.set(custom_delimiter.get())

delimiter_var.trace_add("write", update_delimiter)

root.mainloop()