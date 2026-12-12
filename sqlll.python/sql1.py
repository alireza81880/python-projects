import json
import pandas as pd
import os
def excel_to_json(excel_file,json_file):
    try:
        df=pd.read_excel(excel_file)

        json_data=df.to_json(orient='records',date_format='iso',force_ascii=False)
        with open(json_file,'w',encoding='utf-8') as file:
            file.write(json_data)
        print(f"Excel file'{excel_file}' successfully converted to JSON file '{json_file}'")
    except Exception as e:
        print(f"Error converting excel to json:{e}")
excel_file="sensor_data.xlsx"
json_file="sensor_data.json"

if os.path.exists(excel_file):
    excel_to_json(excel_file,json_file)
else:
    print(f"excel file '{excel_file}'")
#products=[
 #   {"id":1,"date":"11/2","value":12},
  #  {"id":2,"date":"11/3","value":13}
#]
#data=json.dumps(products)

#print(data)
#Path("product.json").write_text(data)

#d=Path("product.json").read_text()
#print(d)
#p=json.loads(d)
#print(p[0]["id"])