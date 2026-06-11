import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
import pickle
model = RandomForestRegressor(n_estimators=100, random_state=42)


data = pd.read_csv('../datasets/train.csv')

# Sahi features list (tumhare columns ke according)
features = ['longitude', 'latitude', 'median_income', 'housing_median_age', 
            'total_rooms', 'total_bedrooms', 'population', 'households', 'ocean_proximity']
target = 'median_house_value'

data = data[features + [target]].dropna()

le = LabelEncoder()
data['ocean_proximity'] = le.fit_transform(data['ocean_proximity'])

X = data[features]
y = data[target]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

print(f"New Model R² Score: {model.score(X_test, y_test):.4f} ")

with open('trained_model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('label_encoder.pkl', 'wb') as f:
    pickle.dump(le, f)

print("✅ Model retrained with Longitude & Latitude – Now run app.py")