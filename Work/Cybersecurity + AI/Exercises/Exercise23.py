import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import (train_test_split)
from sklearn.tree import DecisionTreeClassifier

url = "https://raw.githubusercontent.com/KeithGalli/pandas/master/pokemon_data.csv"
df = pd.read_csv(url)

print(df.head())
X = df[df.columns]
y = df[df.columns[-1]]


selected_cols = [
    "HP",
    "Speed",
    "Sp. Def",
    "Sp. Atk",
    "Attack",
    "Defense"

]
X = X[selected_cols]


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

print(len(X_train))

model = DecisionTreeClassifier()

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print(y_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy*100}%")

