import pandas as pd


excel_file =  'C:/Users/User/Desktop/python/data1.xlsx'
df = pd.read_excel(excel_file)


txt_file = 'C:/Users/User/Desktop/pygal/output.txt'
df.to_csv(txt_file, sep='\t', index=False)

print(f' {excel_file} to {txt_file} t.')
