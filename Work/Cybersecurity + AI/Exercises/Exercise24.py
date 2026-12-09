import pandas as pd
from sklearn.neural_network import MLPClassifier
from sklearn.gaussian_process import GaussianProcessClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("spambase_csv.csv")

# Explore dataset
print(df.head()) # prvite 5 redovi
print("--------")
print(df.info()) # informacii za dataframe
print("--------")
print(df.isna().sum()) # kolku null vrednosti ima  (null -> nan)

# X = df[["word_freq_address", "word_freq_free", "word_freq_money"]]
X = df.drop(columns=["class"]) # zemi gi site koloni osven class
y = df["class"] # zemi ja samo kolonata class

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = DecisionTreeClassifier() # model shto kje go koristime
model.fit(X_train, y_train) # treniranje na model
y_pred = model.predict(X_test)
# y_pred -> rezultati od modelot; y_test -> vistinski rezultati
accuracy = model.score(X_test, y_test)
print(f"Decision tree model accuracy: {accuracy*100}%")
model2 = GaussianProcessClassifier()
model2.fit(X_train, y_train)
y_pred2 = model2.predict(X_test)
accuracy2 = model2.score(X_test, y_test)
print(f"Gaussian process model accuracy: {accuracy2*100}%")
model3 = MLPClassifier()
model3.fit(X_train, y_train)
y_pred3 = model3.predict(X_test)
accuracy3 = model3.score(X_test, y_test)
print(f"Neural network model accuracy: {accuracy3*100}%")