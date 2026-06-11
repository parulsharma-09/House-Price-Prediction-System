import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
from database import init_db, save_prediction

app = Flask(__name__, template_folder='../frontend')
CORS(app)

# Load model and encoder
try:
    with open('trained_model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('label_encoder.pkl', 'rb') as f:
        le = pickle.load(f)
    print("✅ Model loaded successfully!")
except Exception as e:
    print("❌ Model load failed:", e)

init_db()
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        ocean_encoded = le.transform([data['ocean_proximity']])[0]

        input_data = [[
            float(data['longitude']),
            float(data['latitude']),
            float(data['median_income']),
            float(data['housing_median_age']),
            float(data['total_rooms']),
            float(data['total_bedrooms']),
            float(data['population']),
            float(data['households']),
            ocean_encoded
        ]]

        predicted_price = model.predict(input_data)[0]
        
        # 🔥 IMPORTANT FIX: Negative price ko prevent karo
        predicted_price = max(predicted_price, 50000)   # Minimum ₹50,000

        save_prediction(data, predicted_price)

        return jsonify({'predicted_price': float(predicted_price)})

    except Exception as e:
        print("Prediction Error:", e)
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )