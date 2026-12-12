import seaborn as sns
import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y=[2,3,4,5,11]
plt.grid(True)
#sns.histplot(data, kde=True)
sns.lineplot(x=x,y=y)
plt.title("khadi ba seaborn")
plt.xlabel("mehva x")
plt.ylabel("mehvar y")
plt.show()
