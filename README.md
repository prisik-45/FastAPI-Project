#  Insurance Premium Prediction API

Welcome to the **Insurance Premium Prediction API**!  
This project leverages FastAPI to provide a robust, scalable, and easy-to-use RESTful API for predicting insurance premiums based on user input.

---

##  Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [API Endpoints](#api-endpoints)
- [Code Flow](#code-flow)
- [Example Usage](#example-usage)



---

## 📝 Project Overview

This API predicts insurance premiums using a trained machine learning model.  
It accepts user details such as occupation, BMI(weight,height), income, age group, and life risk(smoker), and returns a premium prediction.

---

## ✨ Features

- **FastAPI-powered**: High performance, easy-to-use, and interactive documentation.
- **Input Validation**: Ensures only valid data is processed.
- **Model Versioning**: Check which model version is running.
- **Health Check**: Quickly verify API and model status.
- **JSON Responses**: Machine-friendly outputs for easy integration.

---

## 📁 Project Structure

```
Insurance Prediction/
│
├── api.py                      # Main FastAPI application
├── model/
│   ├── predict.py              # Model loading and prediction logic
│   └── <model_file>.pkl        # Trained machine learning model (required, not included)
├── schema/
│   ├── user_input_validation.py    # User input validation schema
│   └── prediction_validation.py    # Prediction output schema
├── frontend/                   #Frontend application for user interaction
└── README.md                   # Project documentation
```

> **Note:**  
> - The trained model file (`.pkl`) is required in the `model/` directory for predictions.  
> - If you want a user interface, add your frontend code in the `frontend/` directory.

---

## ⚙️ Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/insurance-prediction-api.git
   cd insurance-prediction-api
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the API:**
   ```bash
   uvicorn api:app --reload
   ```

---

## 🔗 API Endpoints

| Method | Endpoint      | Description                              |
|--------|--------------|------------------------------------------|
| GET    | `/`          | Welcome message (human-readable)         |
| GET    | `/health`    | Health check (machine-readable)          |
| POST   | `/predict`   | Predict insurance premium                |

---

## 🔄 Code Flow

1. **User Input**:  
   The user sends a POST request to `/predict` with their details.

2. **Validation**:  
   Input is validated using Pydantic schemas (`User_input`).

3. **Data Preparation**:  
   Input is converted to a pandas DataFrame for model compatibility.

4. **Prediction**:  
   The model (loaded from `model/predict.py`) predicts the premium.

5. **Response**:  
   The API returns the prediction in a structured JSON format.

---

## 📦 Example Usage

### Health Check

```bash
curl http://localhost:8000/health
```

### Predict Premium

```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{
           "occupation": "Engineer",
           "bmi": 24.5,
           "income_Lpa": 10,
           "age_group": 30,
           "life_risk": "Low"
         }'
```

---

> **Made with using FastAPI and Machine Learning**
