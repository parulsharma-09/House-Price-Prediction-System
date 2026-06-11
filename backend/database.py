import sqlite3
from datetime import datetime

def init_db():
   
    conn = sqlite3.connect('predictions.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            median_income REAL,
            housing_median_age REAL,
            total_rooms REAL,
            total_bedrooms REAL,
            population REAL,
            households REAL,
            ocean_proximity TEXT,
            predicted_price REAL,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()
    print("Database initialized!")

def save_prediction(form_data, predicted_price):
   
    conn = sqlite3.connect('predictions.db')
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute('''
        INSERT INTO predictions (median_income, housing_median_age, total_rooms, total_bedrooms,
                                population, households, ocean_proximity, predicted_price, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (form_data['median_income'], form_data['housing_median_age'], form_data['total_rooms'],
          form_data['total_bedrooms'], form_data['population'], form_data['households'],
          form_data['ocean_proximity'], predicted_price, timestamp))
    conn.commit()
    conn.close()
    print("Prediction saved to DB!")