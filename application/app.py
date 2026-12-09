import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="Smart Agriculture",
    page_icon="🌱",
    layout="centered"
)

# Load the trained Random Forest model
MODEL_PATH = Path(__file__).resolve().parent / "model" / "crop_random_forest.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

st.title("🌱 Smart Agriculture - Crop Recommendation")
st.write("Enter the soil and weather details to get a crop recommendation.")

st.subheader("Soil Nutrients")

col1, col2, col3 = st.columns(3)

with col1:
    nitrogen = st.number_input("Nitrogen (N)", min_value=0.0, value=50.0)

with col2:
    phosphorus = st.number_input("Phosphorus (P)", min_value=0.0, value=50.0)

with col3:
    potassium = st.number_input("Potassium (K)", min_value=0.0, value=50.0)

st.subheader("Weather and Soil Conditions")

temperature = st.number_input("Temperature (°C)", value=25.0)
humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=70.0)
ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5)
rainfall = st.number_input("Rainfall (mm)", min_value=0.0, value=100.0)

if st.button("Recommend Crop"):
    try:
        model = load_model()

        # Prepare input using the exact training feature order
        input_data = pd.DataFrame(
            [[nitrogen, phosphorus, potassium,
              temperature, humidity, ph, rainfall]],
            columns=[
                "N", "P", "K", "temperature",
                "humidity", "ph", "rainfall"
            ]
        )

        prediction = model.predict(input_data)[0]

        st.success(f"Recommended Crop: {prediction}")

    except FileNotFoundError:
        st.error("Model file not found. Please check the application/model folder.")

    except Exception as e:
        st.error(f"Prediction error: {e}")