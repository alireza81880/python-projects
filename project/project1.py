import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
from statistics import mode

def process_file():
    # خواندن مسیر فایل CSV
    csv_path = entry.get()
    
    try:
        # خواندن فایل CSV
        df = pd.read_csv(csv_path)
        
        # اطمینان از وجود دادههای عددی
        numeric_cols = df.select_dtypes(include='number').columns
        if len(numeric_cols) == 0:
            messagebox.showerror("خطا", "فایل CSV باید حداقل یک ستون عددی داشته باشد!")
            return
        
        # محاسبه آمارها
        stats = {
            'میانگین': df[numeric_cols].mean(),
            'میانه': df[numeric_cols].median(),
            'نما': df[numeric_cols].apply(lambda x: mode(x)),
            'واریانس': df[numeric_cols].var(),
            'انحراف معیار': df[numeric_cols].std()
        }
        
        # ایجاد DataFrame جدید برای نتایج
        result_df = pd.DataFrame(stats).T
        
        # ذخیره در فایل اکسل
        output_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel Files", "*.xlsx")]
        )
        
        if output_path:
            result_df.to_excel(output_path, engine='openpyxl')
            messagebox.showinfo("موفقیت", "فایل اکسل با موفقیت ذخیره شد!")
            
    except Exception as e:
        messagebox.showerror("خطا", f"خطا در پردازش فایل:\n{str(e)}")

# ایجاد رابط گرافیکی
root = tk.Tk()
root.title("پردازش CSV به Excel")

# تنظیمات ظاهری
frame = tk.Frame(root, padx=20, pady=20)
frame.pack()

# برچسب و ورودی مسیر فایل
tk.Label(frame, text="مسیر فایل CSV:").grid(row=0, column=0)
entry = tk.Entry(frame, width=50)
entry.grid(row=0, column=1)

# دکمه انتخاب فایل
tk.Button(
    frame,
    text="انتخاب فایل",
    command=lambda: entry.insert(0, filedialog.askopenfilename(
        filetypes=[("CSV Files", "*.csv")]
    ))
).grid(row=0, column=2, padx=10)

# دکمه پردازش
tk.Button(
    frame,
    text="پردازش و ذخیره",
    command=process_file
).grid(row=1, column=1, pady=10)

root.mainloop()