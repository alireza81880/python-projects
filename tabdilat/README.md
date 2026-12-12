# 🔄 Excel to Text Converter (`tabdilat`)

[فارسی](#-توضیحات-فارسی) | [English](#-english-description)

---

## 📌 توضیحات فارسی

اسکریپت ساده با `pandas` برای خواندن فایل اکسل (`data1.xlsx`) و تبدیل آن به فایل متنی با جداکننده Tab (`\t`).

### فایل‌ها
- `text_to_exl.py`: خواندن فایل `.xlsx` و خروجی گرفتن با `df.to_csv(..., sep='\t')`.
- `data1.xlsx`: فایل اکسل نمونه.

### پیش‌نیازها
```bash
pip install pandas openpyxl
```

---

## 📌 English Description

Simple `pandas` utility to read an Excel spreadsheet (`data1.xlsx`) and export it as a tab-separated text file.

### Files
- `text_to_exl.py`: Reads `.xlsx` with `pandas` and writes a `\t`-delimited output file.
- `data1.xlsx`: Sample Excel file.

### Requirements
```bash
pip install pandas openpyxl
```
