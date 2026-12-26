import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("globaleconomyindicators.csv") #Opening the CSV

feature_cols = ["Year","Gross Domestic Product (GDP)","Gross National Income(GNI) in USD","Per capita GNI","Population","AMA exchange rate","IMF based exchange rate","Total Value Added","Final consumption expenditure","Household consumption expenditure (including Non-profit institutions serving households)","General government final consumption expenditure","Gross capital formation","Gross fixed capital formation (including Acquisitions less disposals of valuables)","Exports of goods and services","Imports of goods and services","Agriculture, hunting, forestry, fishing (ISIC A-B)","Construction (ISIC F)","Manufacturing (ISIC D)","Mining, Manufacturing, Utilities (ISIC C-E)","Other Activities (ISIC J-P)","Transport, storage and communication (ISIC I)","Wholesale, retail trade, restaurants and hotels (ISIC G-H)"]
#Defining columns to use for training
countriesdata = {}
countries = []
#Saves data on countries trained
for country, g in df.groupby("Country"): #Takes dataframe and separates by country, then takes country column separate from the rest of the data
    g = g.copy()
    latest_row = g[feature_cols].tail(1).copy() #Takes the last row of the dataframe with only the training columns
    latest_row["Year"] = latest_row["Year"] + 1 #We add +1 to the year to get the training year

    g["next_GDP"] = g["Gross Domestic Product (GDP)"].shift(-1) #We get next year's GDP for the training
    trainingset = g.dropna() #We drop the most recent row, as it doesn't have a next GDP

    if len(trainingset) < 3:
        print(f"Not enough data for this country, {country}")
        continue
    #For countries with not a lot of data, albeit most do have data.

    X = trainingset[feature_cols]
    y = trainingset["next_GDP"]
    #X is all the columns we use for training
    #Y is the target
    traineddata = make_pipeline(StandardScaler(), Ridge(alpha=100.0)).fit(X, y)
    #Model training using the Ridge regression model
    countriesdata[country.lower()] = (country, traineddata, latest_row)
    countries.append(country)
    #Saving the country model data for user
countries.sort()
while True:
    name = input("Enter country name, 'countries' for a list of available countries, or 'quit' to quit: ").strip()
    if name.lower() == "quit":
        break
    if name.lower() == "countries":
        for i in countries:
            print(i)
        continue
    #User inputs
    entry = countriesdata.get(name.lower())
    if not entry:
        print("Country not found or not enough data.")
        continue
    #Finds country data and saves it to entry
    dataname, traineddata, latest_row = entry
    #Unpacks entry
    next_year = int(latest_row["Year"].iloc[0])
    #Reading the year column to get the next year
    prediction = float(traineddata.predict(latest_row)[0])
    #Prediction of the GDP and saving to file
    print(f"{dataname} — predicted {next_year} GDP: {prediction}$")
    #Printing output