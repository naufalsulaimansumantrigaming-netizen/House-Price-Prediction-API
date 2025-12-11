# 🏠 House Price Prediction API

A lightweight Machine Learning API designed to predict house prices based on input features. This project marks my first step in moving models from a Jupyter Notebook environment into a deployable backend service.

## 🚀 Overview
The goal of this project was to operationalize a **Gradient Boosting Regressor** model. Instead of just analyzing data, I wrapped the trained model in a **Flask** application to serve real-time predictions via HTTP requests.

## 🛠️ Tech Stack
* **Python 3.x**
* **Flask** (Web Framework)
* **Scikit-Learn** (Machine Learning)
* **Joblib** (Model Serialization)

## 💻 How to Run
1. Clone the repository.
2. Run the Flask Server: `python testing_deploy.py`
3. Test the Endpoint: Send a POST request to `http://127.0.0.1:5000/predict` with your data.
