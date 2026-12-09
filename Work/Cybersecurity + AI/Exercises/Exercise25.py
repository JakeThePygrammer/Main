import pandas as pd
import seaborn as sns
from matplotlib import pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("student_dropout.csv")
print(df.head(11))
print(df.shape)
print(df.info())
print(df[df.isnull().any(axis=1)])
print(df[df.duplicated()])
df = df.drop_duplicates()
print("Mean")
print(df.mean(numeric_only=True))
print("Median")
print(df.median(numeric_only=True))
print("Mode")
print(df.mode(numeric_only=True).iloc[0])
print("Correlation")
print(df.corr(numeric_only=True))
co_mtx = df.corr(numeric_only=True)
sns.heatmap(co_mtx, cmap="YlGnBu", annot=True)
plt.show()
df.to_csv("clean_data.csv", index=False)
X = df.drop(columns=["dropout","student_id","gender","program"]) # zemi gi site koloni osven class
y = df["dropout"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = DecisionTreeClassifier() # model shto kje go koristime
model.fit(X_train, y_train) # treniranje na model
y_pred = model.predict(X_test)
# y_pred -> rezultati od modelot; y_test -> vistinski rezultati
accuracy = model.score(X_test, y_test)
print(f"Decision tree model accuracy: {accuracy*100}%")
lr = LogisticRegression(max_iter=1000)
lr.fit(X_train, y_train)
lr_pred = lr.predict(X_test)
accuracy2 = lr.score(X_test, y_test)
print(f"Gaussian process model accuracy: {accuracy2*100}%")
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)
knn_pred = knn.predict(X_test)
accuracy3 = knn.score(X_test, y_test)
print(f"Neural network model accuracy: {accuracy3*100}%")