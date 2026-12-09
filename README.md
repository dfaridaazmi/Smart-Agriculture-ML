🌱 Smart Agriculture ML – Crop Recommendation System

Project Overview

Smart Agriculture ML is a machine learning-based crop recommendation system that predicts suitable crops based on soil nutrients and environmental conditions.

The system uses soil and weather parameters to recommend crops through a simple and interactive Streamlit web application.

Live Application

Try the application here:

https://smart-agriculture-ml-bk7o5o9gypxovy47mlhqhf.streamlit.app/

Objectives

- Analyze soil and weather conditions.
- Apply machine learning algorithms for crop prediction.
- Compare Decision Tree and Random Forest models.
- Recommend suitable crops through a web application.

Input Features

The application accepts seven input parameters:

1. Nitrogen (N)
2. Phosphorus (P)
3. Potassium (K)
4. Temperature
5. Humidity
6. Soil pH
7. Rainfall

Output: Recommended crop name.

Machine Learning Models

Two machine learning algorithms are used:

- Decision Tree Classifier
- Random Forest Classifier

Model Comparison

Metric| Decision Tree| Random Forest
Accuracy| 85%| 94%
Precision| 86%| 94.25%
Recall| 85%| 94%
F1-Score| 85%| 93.86%

Based on the reported evaluation results, Random Forest achieved better performance and was integrated into the prediction application.

Application Features

- User-friendly Streamlit interface.
- Soil nutrient input fields.
- Weather condition input fields.
- Machine learning-based crop prediction.
- Instant crop recommendation.

Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

Project Structure

Smart-Agriculture-ML/
│
├── application/
│   ├── app.py
│   ├── requirements.txt
│   └── model/
│       └── crop_random_forest.pkl
│
├── Member2_Random_Forest/
│   ├── Member2_Random_Forest.ipynb
│   ├── crop_random_forest.pkl
│   ├── member2_model_comparison.csv
│   ├── member2_feature_importance.csv
│   └── README.md
│
├── Crop_Project_EDA.ipynb
├── crop_recommendation_synthetic_500.csv
└── README.md

How to Run Locally

1. Clone the repository:

git clone https://github.com/dfaridaazmi/Smart-Agriculture-ML.git

2. Open the project folder:

cd Smart-Agriculture-ML

3. Install the required libraries:

pip install -r application/requirements.txt

4. Run the application:

python -m streamlit run application/app.py

Team Contributions

- Member 1: Dataset processing, exploratory data analysis and Decision Tree model development.
- Member 2: Feature analysis, Random Forest model development and model comparison.
- Member 3: Streamlit application development, model integration, prediction testing and deployment.

Future Scope

- Use real-world agricultural datasets.
- Include geographical location and seasonal information.
- Improve prediction performance using additional agricultural parameters.
- Expand the system with more agricultural recommendations.

Note

The current project uses a synthetic agricultural dataset for model development and evaluation. Predictions are model-based recommendations and should not be treated as guaranteed farming outcomes.

---

Project: Smart Agriculture ML – Crop Recommendation System