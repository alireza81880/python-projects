import pandas as pd

sample_data = {
    "Month": ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور"],
    "Sales": [12000000, 18500000, 9500000, 21000000, 17500000, 22500000],
    "Cost": [8000000, 9500000, 11000000, 12500000, 15000000, 14000000]
}

df = pd.DataFrame(sample_data)
df.to_excel("sample_data.xlsx", index=False)
print("✅ فایل نمونه ساخته شد: sample_data.xlsx")