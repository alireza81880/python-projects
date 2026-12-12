import tkinter as tk
from tkinter import filedialog
import pandas as pd
import plotly.express as px
from fpdf import FPDF
import os

# ======== ۱. ساختار پوشه‌ها ======== 
if not os.path.exists('outputs'):
    os.makedirs('outputs')

# ======== ۲. توابع اصلی ========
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
    # تغییر ۱: تنظیم فونت فارسی برای نمودار
    fig = px.bar(df, x='Month', y='Sales', title='فروش ماهانه')
    
    # تغییر ۲: افزودن پشتیبانی از راست‌چین و فونت فارسی
    fig.update_layout(
        font_family="B Nazanin, Tahoma, Arial",
        title_font_size=20,
        xaxis_title=None,
        yaxis_title="مبلغ (ریال)",
        uniformtext_minsize=12
    )
    
    # تغییر ۳: ذخیره با کیفیت بالاتر
    fig.write_html("outputs/sales_chart.html")
    fig.write_image("outputs/sales_chart.png", scale=2)  # کیفیت ۲برابر
def create_pdf(df, total_sales, errors):
    """تولید گزارش PDF"""
    pdf = FPDF()
    pdf.add_page()
    pdf.add_font('DejaVu', '', 'DejaVuSansCondensed.ttf', uni=True)

    pdf.set_font('DejaVu', '', 14)
   
    # عنوان
    pdf.cell(200, 10, txt="گزارش فروش هوشمند", ln=True, align='C')
    
    # اطلاعات کلی
    pdf.cell(200, 10, txt=f"• مجموع فروش: {total_sales:,.0f} تومان", ln=True)
    pdf.cell(200, 10, txt=f"• تعداد رکوردها: {len(df)}", ln=True)
    
    # خطاها
    if errors:
        pdf.set_text_color(255, 0, 0)
        pdf.cell(200, 10, txt="\nخطاهای شناسایی شده:", ln=True)
        for error in errors:
            pdf.cell(200, 8, txt=f"- {error}", ln=True)
        pdf.set_text_color(0, 0, 0)
    
    # افزودن نمودار
    pdf.ln(10)
    pdf.cell(200, 10, txt="نمودار فروش ماهانه:", ln=True)
    pdf.image("outputs/sales_chart.png", x=25, w=160)
    
    pdf.output("outputs/final_report.pdf")

def process_file(file_path):
    """پردازش اصلی فایل"""
    try:
        df = pd.read_excel(file_path)
        
        # ۱. اعتبارسنجی داده‌ها
        errors = validate_data(df)
        
        # ۲. محاسبات
        total_sales = df['Sales'].sum() if 'Sales' in df.columns else 0
        
        # ۳. تولید نمودار
        if 'Month' in df.columns and 'Sales' in df.columns:
            generate_plot(df)
        
        # ۴. ساخت گزارش PDF
        create_pdf(df, total_sales, errors)
        
        status_label.config(text=f"✅ گزارش ساخته شد! | خطاها: {len(errors)}")
        
    except Exception as e:
        status_label.config(text=f"❌ خطا: {str(e)}")

# ======== ۳. رابط گرافیکی ========
def upload_file():
    file_path = filedialog.askopenfilename(filetypes=[("Excel Files", "*.xlsx")])
    if file_path:
        process_file(file_path)

# ایجاد پنجره
root = tk.Tk()
root.title("سیستم اتوماسیون گزارش‌گیری")
root.geometry("400x200")

# دکمه آپلود
btn_upload = tk.Button(root, 
                       text="انتخاب فایل اکسل", 
                       command=upload_file,
                       font=("B Nazanin", 14),
                       bg="#4CAF50",
                       fg="white")
btn_upload.pack(pady=40)

# لیبل وضعیت
status_label = tk.Label(root, text="...در انتظار انتخاب فایل", font=("B Nazanin", 12))
status_label.pack()

root.mainloop()