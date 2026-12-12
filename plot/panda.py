import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data={
    'x':[1,2,3,4,5],
    'y':[2,3,5,7,11]
}
df=pd.DataFrame(data)
plt.grid(True)
#plt.plot(df['x'],df['y'])
sns.histplot(df,kde=True)
#sns.lineplot(x='x',y='y',data=df)
plt.title("nmodar")
plt.xlabel("mehvar x")
plt.ylabel("mehvar y")
plt.show()