import tkinter as tk
from tkinter import filedialog
import pandas as pd
import plotly.express as px
from fpdf import FPDF
from fpdf.enums import XPos, YPos

import os
import sys
import locale
import matplotlib.font_manager as fm
from datetime import datetime
import subprocess

# ======== ۱. تنظیمات اولیه ========
# تنظیم encoding سیستم
class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 16)
        self.cell(0, 10, "گزارش سیستم", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

pdf = PDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.cell(text="این یک تست است", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.output("report.pdf")
sys_encoding = locale.getpreferredencoding()

# ایجاد پوشه خروجی
if not os.path.exists('outputs'):
    os.makedirs('outputs')

# ======== ۲. یافتن فونت فارسی ========
def find_persian_font():
    """جستجوی فونت فارسی در سیستم"""
    persian_fonts = ['B Nazanin', 'IranNastaliq', 'IRANSans', 'B Titr', 'B Yekan']
    for font in fm.findSystemFonts():
        font_name = os.path.splitext(os.path.basename(font))[0]
        for pf in persian_fonts:
            if pf.lower() in font_name.lower():
                return font
    return None

persian_font_path = find_persian_font() or "Arial"

# ======== ۳. توابع اصلی ========
def validate_data(df):
    """بررسی خطاهای داده"""
    errors = []
    if 'Sales' in df.columns:
        if (df['Sales'] < 0).any():
            errors.append("❌ مقادیر منفی در ستون Sales")
        if (df['Sales'] > 100000).any():
            errors.append("⚠️ داده‌های پرت (Outlier) در فروش")
    else:
        errors.append("❌ ستون 'Sales' وجود ندارد!")
    return errors

def generate_plot(df):
    """تولید نمودار با پشتیبانی فارسی"""
    # بررسی نصب kaleido
    try:
        import kaleido
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "kaleido"])
        import kaleido
    
    # ایجاد نمودار
    fig = px.bar(df, x='Month', y='Sales', title='فروش ماهانه')
    
    # تنظیمات فونت و چیدمان
    fig.update_layout(
        font_family=os.path.basename(persian_font_path) + ", Tahoma, Arial",
        title_font_size=16,
        yaxis_title="مبلغ (ریال)",
        uniformtext_minsize=10
    )
    
    # ذخیره نمودار
    fig.write_html("outputs/sales_chart.html", encoding=sys_encoding)
    fig.write_image("outputs/sales_chart.png", scale=1.5)

def format_persian_number(number):
    """فرمت‌دهی اعداد به سبک فارسی"""
    persian_digits = '۰۱۲۳۴۵۶۷۸۹'
    formatted = f"{number:,.0f}".replace(",", "٬")
    return ''.join(persian_digits[int(d)] if d.isdigit() else d for d in formatted)

def create_pdf(df, total_sales, errors):
    """تولید گزارش PDF با پشتیبانی فارسی"""
    pdf = FPDF()
    pdf.add_page()
    
    # افزودن فونت فارسی
    pdf.add_font('Persian', '', persian_font_path, uni=True)
    pdf.set_font('Persian', '', 12)
    
    # عنوان گزارش
    pdf.cell(0, 15, "گزارش فروش هوشمند", align=enums.Align.C, ln=True)
    pdf.ln(5)
    
    # اطلاعات کلی
    pdf.set_font('Persian', '', 12)
    pdf.cell(0, 10, f"• تاریخ تولید گزارش: {datetime.now().strftime('%Y/%m/%d %H:%M')}", align=enums.Align.R, ln=True)
    pdf.cell(0, 10, f"• مجموع فروش: {format_persian_number(total_sales)} تومان", align=enums.Align.R, ln=True)
    pdf.cell(0, 10, f"• تعداد رکوردها: {format_persian_number(len(df))}", align=enums.Align.R, ln=True)
    
    # نمایش خطاها
    if errors:
        pdf.set_text_color(255, 0, 0)
        pdf.ln(5)
        pdf.cell(0, 10, "خطاهای شناسایی شده:", align=enums.Align.R, ln=True)
        for error in errors:
            pdf.cell(0, 8, f"- {error}", align=enums.Align.R, ln=True)
        pdf.set_text_color(0, 0, 0)
    
    # افزودن نمودار
    pdf.ln(10)
    pdf.cell(0, 10, "نمودار فروش ماهانه:", align=enums.Align.C, ln=True)
    pdf.image("outputs/sales_chart.png", x=25, w=160)
    
    # ذخیره گزارش
    pdf.output("outputs/final_report.pdf")

def process_file(file_path):
    """پردازش اصلی فایل"""
    try:
        # خواندن فایل اکسل
        df = pd.read_excel(file_path, engine='openpyxl')
        
        # اعتبارسنجی داده‌ها
        errors = validate_data(df)
        
        # محاسبات
        total_sales = df['Sales'].sum() if 'Sales' in df.columns else 0
        
        # تولید نمودار
        if 'Month' in df.columns and 'Sales' in df.columns:
            generate_plot(df)
        
        # ساخت گزارش PDF
        create_pdf(df, total_sales, errors)
        
        # نمایش وضعیت
        status_text = f"✅ گزارش ساخته شد! | خطاها: {len(errors)}"
        status_label.config(text=status_text)
        
    except Exception as e:
        # مدیریت و ذخیره خطا
        error_msg = f"❌ خطا: {str(e)}"
        if len(error_msg) > 50:
            error_msg = error_msg[:47] + "..."
        status_label.config(text=error_msg)
        
        # ذخیره خطا در فایل
        with open("outputs/error_log.txt", "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] {str(e)}\n")

# ======== ۴. رابط گرافیکی ========
def upload_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Excel Files", "*.xlsx"), ("All Files", "*.*")]
    )
    if file_path:
        process_file(file_path)

# ایجاد پنجره اصلی
root = tk.Tk()
root.title("سیستم اتوماسیون گزارش‌گیری فروش")
root.geometry("500x250")

# تنظیم فونت برای GUI
try:
    gui_font = ("B Nazanin", 14)
except:
    gui_font = ("Tahoma", 12)

# استایل‌ها
bg_color = "#f0f8ff"
btn_style = {
    "font": gui_font,
    "bg": "#4CAF50",
    "fg": "white",
    "padx": 20,
    "pady": 10,
    "borderwidth": 2,
    "relief": "groove"
}

# تنظیم پس‌زمینه
root.configure(bg=bg_color)

# دکمه آپلود
btn_frame = tk.Frame(root, bg=bg_color)
btn_frame.pack(pady=30)

btn_upload = tk.Button(btn_frame, text="انتخاب فایل اکسل", command=upload_file, **btn_style)
btn_upload.pack()

# لیبل وضعیت
status_label = tk.Label(
    root, 
    text="...در انتظار انتخاب فایل",
    font=gui_font,
    bg=bg_color,
    fg="#333333"
)
status_label.pack(pady=20)

# راهنما
help_label = tk.Label(
    root,
    text="فایل اکسل باید شامل ستون‌های Month و Sales باشد",
    font=("Tahoma", 9),
    bg=bg_color,
    fg="#666666"
)
help_label.pack(side="bottom", pady=10)

root.mainloop()
