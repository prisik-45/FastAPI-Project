import streamlit as st
import requests

st.title("Insurance Premium Prediction")

st.header("Enter Patient Details")

occupation = st.selectbox("Occupation", ["employed", "unemployed", "retired"])
age = st.number_input("Age", min_value=1, max_value=119, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=70.0)
height = st.number_input("Height (meters)", min_value=0.5, max_value=2.5, value=1.7)
income = st.number_input("Income per month (INR)", min_value=1.0, value=50000.0)
smoker = st.selectbox("Smoker", ["No", "Yes"])

if st.button("Predict Insurance Premium"):
    user_input = {
        "age": int(age),
        "weight": float(weight),
        "height": float(height),
        "income": float(income),
        "smoker": True if smoker == "Yes" else False,
        "occupation": occupation
    }
    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=user_input
        )
        if response.status_code == 200:
            result = response.json()
            # Handle both direct dict or {"response": ...}
            prediction = result.get("response", result)
            st.subheader("Prediction Results")
            st.write(f"**Predicted Category:** {prediction['predicted_category']}")
            st.write(f"**Confidence:** {prediction['probability']:.2f}")
            st.write("**Category Probabilities:**")
            st.json(prediction['category_probabilities'])
        else:
            st.error(f"Error: {response.status_code} - {response.text}")
    except Exception as e:
        st.error(f"Request failed: {e}")
