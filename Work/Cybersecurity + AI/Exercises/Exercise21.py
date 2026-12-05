from sklearn.metrics import accuracy_score
from sklearn.model_selection import (train_test_split)
from sklearn.tree import DecisionTreeClassifier

# failed attempts, new_device
X = [[0,0], [1,0], [0,1],
[2,0], [6,1], [8,0],
[5,1], [9,1], [3,0],
[7,0], [1,1], [4,1]]

y = [0,0,0,0,1,1,1,1,0,1,0,1]

print(X, y)
print(len(X))
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
# go delime na mnozhestvo za treniranje
# i mnozhestvo za testiranje

print(len(X_train))

model = DecisionTreeClassifier() # kreirame nov model

model.fit(X_train, y_train) # treniranje na modelot, tuka modelot uchi

y_pred = model.predict(X_test) # novi predictions od modelot za test mnozhestvoto
print(X_test) #testing dataset
print(y_pred, y_test) # y_pred - odgovori od modelot; y_test -> vistinski oznaki

accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy*100:.2f}%")