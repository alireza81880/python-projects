import pandas as pd
import matplotlib.pyplot as plt
#df=pd.read_excel('data.xlsx',sheet_name='Sheet1')
#plt.plot(df['x'],df['y'])
#plt.title("nmodar")
#plt.xlabel("mehvar x")
#plt.ylabel("mehvar y")
#plt.show()
data={
    'x':[1,2,3,4,5],
    'y':[2,3,5,7,11]
}
plt.grid(True)
df=pd.DataFrame(data)
df.to_excel('data1.xlsx',index=False,sheet_name='Sheet1')
df=pd.read_excel('data1.xlsx',sheet_name='Sheet1')
plt.plot(df['x'],df['y'])
plt.show()
