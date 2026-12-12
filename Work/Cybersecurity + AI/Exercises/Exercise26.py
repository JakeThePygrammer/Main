import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, OrdinalEncoder, OneHotEncoder
from sklearn.linear_model import LogisticRegression


pd.set_option('display.max_columns', None)

df = pd.DataFrame({
    "Age": [22, 35, 45, 28, 52, 31, 25, 40, 29, 48],
    "Salary": [25000, 65000, 85000, 42000, 120000,
               55000, 30000, 75000, 48000, 500000],
    "City": ["Skopje", "Ohrid", "Bitola", "Skopje",
             "Ohrid", "Skopje", "Bitola", "Ohrid",
             "Skopje", "Bitola"],
    "Department": ["IT", "HR", "Finance", "IT",
                   "Marketing", "HR", "IT", "Finance",
                   "Marketing", "IT"],
    "Experience": ["Junior", "Mid", "Senior", "Junior",
                   "Senior", "Mid", "Junior", "Senior",
                   "Mid", "Senior"],
    "Education": ["Bachelor", "Master", "PhD", "High School",
                  "Bachelor", "Master", "Bachelor", "PhD",
                  "Master", "Bachelor"],
    "Remote": ["Yes", "No", "Yes", "No", "Yes",
               "Yes", "No", "Yes", "No", "Yes"],
    "Promoted": ["No", "Yes", "Yes", "No", "Yes",
                 "No", "No", "Yes", "No", "Yes"]
})

encoder = LabelEncoder()
y = encoder.fit_transform(df["Remote"])
df["Remote"] = y

encoder = LabelEncoder()
y = encoder.fit_transform(df["Promoted"])
df["Promoted"] = y

encoder = OrdinalEncoder(categories=[["Junior", "Mid", "Senior"]])
df["Experience"] = encoder.fit_transform(df[["Experience"]]).ravel()

encoder = OrdinalEncoder(categories=[["High School", "Bachelor", "Master", "PhD"]])
df["Education"] = encoder.fit_transform(df[["Education"]]).ravel()

encoder = OneHotEncoder(
    sparse_output=False,
    handle_unknown="ignore"
)
result = encoder.fit_transform(df[["City"]])
encoded_df = pd.DataFrame(
    result, columns=encoder.get_feature_names_out()
)
for i in encoded_df:
    df[i] = encoded_df[i]

encoder = OneHotEncoder(
    sparse_output=False,
    handle_unknown="ignore"
)
result = encoder.fit_transform(df[["Department"]])
encoded_df = pd.DataFrame(
    result, columns=encoder.get_feature_names_out()
)
for i in encoded_df:
    df[i] = encoded_df[i]


df = df.drop("City", axis=1)
df = df.drop("Department", axis=1)

X = df.drop(columns=["Remote"]) # zemi gi site koloni osven class
y = df["Remote"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)

lr = LogisticRegression(max_iter=99999)
lr.fit(X_train, y_train)
lr_pred = lr.predict(X_test)
accuracy2 = lr.score(X_test, y_test)
print(f"Model accuracy: {accuracy2*100}%")