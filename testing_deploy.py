from flask import Flask, request, jsonify
import joblib

# inisialisasi aplikasi Flask
app = Flask(__name__)

# memuat model yang telah disimpan
joblib_model = joblib.load('gbr_model.joblib') # pastikan file model ada di direktori yang sama

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json['data'] # mengambil data dari request JSON
    prediction = joblib_model.predict(data) # melakukan prediksi (harus dalam bentuk array 2d
    return jsonify({'prediction': prediction.tolist()}) # mengembalikan hasil prediksi dalam format JSON

if __name__ == '__main__':
    app.run(debug=True)
