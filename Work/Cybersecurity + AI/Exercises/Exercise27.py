import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

# 1. Create dataset

data = {
"failed_attempts": [0, 1, 8, 12, 0, 2, 15, 1, 7, 0,
10, 2, 9, 1, 0, 6, 3, 11, 0, 8, 5],

"login_hour": [10, 14, 3, 2, 12, 16, 1, 9, 4, 11,
2, 15, 3, 13, 17, 1, 18, 4, 8, 2, 5],

"new_device": [0, 0, 1, 1, 0, 0, 1, 1, 1, 0,
1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0],

"foreign_ip": [0, 0, 1, 1, 0, 0, 1, 0, 1, 0,
1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1],

"suspicious": [0, 0, 1, 1, 0, 0, 1, 0, 1, 0,
1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

print(df.head())

# 2. Features and target

X = df.drop(columns=["suspicious"]) # samo failed_attempts, login_hour, new_device, foreign_ip
y = df["suspicious"]

# 3. Split dataset

X_train, X_test, y_train, y_test = train_test_split(
X, y,
test_size=0.25,
random_state=42,
stratify=y
)

# 4. Create model

model = DecisionTreeClassifier(
max_depth=3,
random_state=42
)

# 5. Train model

model.fit(X_train, y_train)

# 6. Make predictions

y_pred = model.predict(X_test)

print("Actual:", y_test.values)
print("Predicted:", y_pred)

# 7. Evaluate model

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion matrix:")
print(confusion_matrix(y_test, y_pred))

# 8. Visualize decision tree

plt.figure(figsize=(12, 6))

plot_tree(
model,
feature_names=X.columns,
class_names=["Normal", "Suspicious"],
filled=True
)

plt.show()

# 9. Predict a new login

new_login = pd.DataFrame({
"failed_attempts": [10],
"login_hour": [3],
"new_device": [1],
"foreign_ip": [1]
})

prediction = model.predict(new_login)[0]

if prediction == 1:
    print("WARNING: Suspicious login!")
else:
    print("Normal login.")

model = LogisticRegression()

# 5. Train model

model.fit(X_train, y_train)

# 6. Make predictions

y_pred = model.predict(X_test)

print("Actual:", y_test.values)
print("Predicted:", y_pred)

# 7. Evaluate model

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion matrix:")
print(confusion_matrix(y_test, y_pred))

# 8. Visualize decision tree

# 9. Predict a new login

new_login = pd.DataFrame({
    "failed_attempts": [10],
    "login_hour": [3],
    "new_device": [1],
    "foreign_ip": [1]
})

prediction = model.predict(new_login)[0]

if prediction == 1:
    print("WARNING: Suspicious login!")
else:
    print("Normal login.")
model = RandomForestClassifier()

# 5. Train model

model.fit(X_train, y_train)

# 6. Make predictions

y_pred = model.predict(X_test)

print("Actual:", y_test.values)
print("Predicted:", y_pred)

# 7. Evaluate model

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion matrix:")
print(confusion_matrix(y_test, y_pred))

# 9. Predict a new login

new_login = pd.DataFrame({
    "failed_attempts": [10],
    "login_hour": [3],
    "new_device": [1],
    "foreign_ip": [1]
})

prediction = model.predict(new_login)[0]

if prediction == 1:
    print("WARNING: Suspicious login!")
else:
    print("Normal login.")
model = SVC()

# 5. Train model

model.fit(X_train, y_train)

# 6. Make predictions

y_pred = model.predict(X_test)

print("Actual:", y_test.values)
print("Predicted:", y_pred)

# 7. Evaluate model

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion matrix:")
print(confusion_matrix(y_test, y_pred))

# 9. Predict a new login

new_login = pd.DataFrame({
    "failed_attempts": [10],
    "login_hour": [3],
    "new_device": [1],
    "foreign_ip": [1]
})

prediction = model.predict(new_login)[0]

if prediction == 1:
    print("WARNING: Suspicious login!")
else:
    print("Normal login.")
