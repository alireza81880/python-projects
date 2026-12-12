

from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
iris = load_iris()
feature=iris.data
label=iris.target

X_train, X_test, y_train, y_test = train_test_split(feature, label, test_size=0.2)

model=KNeighborsClassifier(n_neighbors=7)
model.fit(X_train,y_train)
y_pred=model.predict(X_test)
accursy=accuracy_score(y_test,y_pred)
print("accurcy:{:.2f}".format(accursy*100))