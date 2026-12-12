import sys
import subprocess
import tkinter as tk
from tkinter import filedialog
import pandas as pd
import plotly.express as px
import os
import locale
import matplotlib.font_manager as fm
from datetime import datetime

# ======== 1. Ensure required packages are installed ========
def install_packages():
    packages = ["fpdf2", "plotly", "kaleido", "openpyxl", "matplotlib"]
    for package in packages:
        try:
            __import__(package)
        except ImportError:
            print(f"Installing {package}...")
            subprocess.run([sys.executable, "-m", "pip", "install", package], check=True)

install_packages()

# Now import FPDF after installation
from fpdf import FPDF
from fpdf.enums import XPos, YPos, Align

# ======== 2. System settings ========
sys_encoding = locale.getpreferredencoding()

# Create output directory
if not os.path.exists('outputs'):
    os.makedirs('outputs')

# ======== 3. Find Persian font ========
def find_persian_font():
    """Find Persian font in the system"""
    persian_fonts = ['B Nazanin', 'IranNastaliq', 'IRANSans', 'B Titr', 'B Yekan']
    for font in fm.findSystemFonts():
        font_name = os.path.splitext(os.path.basename(font))[0]
        for pf in persian_fonts:
            if pf.lower() in font_name.lower():
                return font
    return None

persian_font_path = find_persian_font() or "Arial"

# ======== 4. Main functions ========
def validate_data(df):
    """Validate data for errors"""
    errors = []
    if 'Sales' in df.columns:
        if (df['Sales'] < 0).any():
            errors.append("❌ Negative values in Sales column")
        if (df['Sales'] > 100000).any():
            errors.append("⚠️ Outliers detected in Sales")
    else:
        errors.append("❌ 'Sales' column not found!")
    return errors

def generate_plot(df):
    """Generate plot with Persian support"""
    # Create plot
    fig = px.bar(df, x='Month', y='Sales', title='Monthly Sales')

    # Font and layout settings
    fig.update_layout(
        font_family=os.path.basename(persian_font_path) + ", Tahoma, Arial",
        title_font_size=16,
        yaxis_title="Amount (Rial)",
        uniformtext_minsize=10
    )

    # Save plot
    fig.write_html("outputs/sales_chart.html", encoding=sys_encoding)
    fig.write_image("outputs/sales_chart.png", scale=1.5)

def format_persian_number(number):
    """Format numbers in Persian style"""
    persian_digits = '۰۱۲۳۴۵۶۷۸۹'
    formatted = f"{number:,.0f}".replace(",", "٬")
    return ''.join(persian_digits[int(d)] if d.isdigit() else d for d in formatted)

def create_pdf(df, total_sales, errors):
    """Generate PDF report with Persian support"""
    pdf = FPDF()
    pdf.add_page()
    
    # Add Persian font
    pdf.add_font('Persian', '', persian_font_path, uni=True)
    pdf.set_font('Persian', '', 12)

    # Report title
    pdf.cell(0, 15, "Sales Intelligence Report", align=Align.C, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(5)

    # General information
    pdf.set_font('Persian', '', 12)
    pdf.cell(0, 10, f"• Report generation date: {datetime.now().strftime('%Y/%m/%d %H:%M')}", align=Align.R, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.cell(0, 10, f"• Total sales: {format_persian_number(total_sales)} Tomans", align=Align.R, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.cell(0, 10, f"• Record count: {format_persian_number(len(df))}", align=Align.R, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Display errors
    if errors:
        pdf.set_text_color(255, 0, 0)
        pdf.ln(5)
        pdf.cell(0, 10, "Detected errors:", align=Align.R, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        for error in errors:
            pdf.cell(0, 8, f"- {error}", align=Align.R, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_text_color(0, 0, 0)

    # Add chart
    pdf.ln(10)
    pdf.cell(0, 10, "Monthly Sales Chart:", align=Align.C, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.image("outputs/sales_chart.png", x=25, w=160)

    # Save report
    pdf.output("outputs/final_report.pdf")

def process_file(file_path):
    """Main file processing"""
    try:
        # Read Excel file
        df = pd.read_excel(file_path, engine='openpyxl')
        
        # Validate data
        errors = validate_data(df)
        
        # Calculations
        total_sales = df['Sales'].sum() if 'Sales' in df.columns else 0
        
        # Generate plot
        if 'Month' in df.columns and 'Sales' in df.columns:
            generate_plot(df)
        
        # Create PDF report
        create_pdf(df, total_sales, errors)
        
        # Display status
        status_text = f"✅ Report generated! | Errors: {len(errors)}"
        status_label.config(text=status_text)
        
    except Exception as e:
        # Handle and save error
        error_msg = f"❌ Error: {str(e)}"
        if len(error_msg) > 50:
            error_msg = error_msg[:47] + "..."
        status_label.config(text=error_msg)
        
        # Save error to file
        with open("outputs/error_log.txt", "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now()}] {str(e)}\n")

# ======== 5. GUI Interface ========
def upload_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Excel Files", "*.xlsx"), ("All Files", "*.*")]
    )
    if file_path:
        process_file(file_path)

# Create main window
root = tk.Tk()
root.title("Sales Reporting Automation System")
root.geometry("500x250")

# Set GUI font
try:
    gui_font = ("B Nazanin", 14)
except:
    gui_font = ("Tahoma", 12)

# Styles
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

# Configure background
root.configure(bg=bg_color)

# Upload button
btn_frame = tk.Frame(root, bg=bg_color)
btn_frame.pack(pady=30)
btn_upload = tk.Button(btn_frame, text="Select Excel File", command=upload_file, **btn_style)
btn_upload.pack()

# Status label
status_label = tk.Label(
    root,
    text="...Waiting for file selection",
    font=gui_font,
    bg=bg_color,
    fg="#333333"
)
status_label.pack(pady=20)

# Help label
help_label = tk.Label(
    root,
    text="Excel file must contain Month and Sales columns",
    font=("Tahoma", 9),
    bg=bg_color,
    fg="#666666"
)
help_label.pack(side="bottom", pady=10)

root.mainloop()