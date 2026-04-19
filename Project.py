# Beginner Level Disease Prediction App using Streamlit (Dataset Based)
# College Project - using Dataset
# NOTE: Educational purpose only. Consult a doctor. 



# This webpage create by using streamlit and pandas to predict diseases based on symptoms and dataset averages. 
# It includes heart disease, diabetes, and eye disease predictions with user inputs for better accuracy. Always consult 
# a healthcare professional for medical advice.



# Import necessary libraries
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt



df=pd.read_csv("cleaned_healthcare_dataset.csv")
# ---------------- LOAD DATASET ----------------
@st.cache_data #This is use for cleaning the load dataset.
def load_data():
    try:
        df = pd.read_csv("cleaned_healthcare_dataset.csv")
    except:
        df = pd.DataFrame()
    return df

data = load_data()

# ---------------- APP TITLE ----------------
st.title("This is collage project. Disease Prediction webpage using dataset")
st.write("This is educational purposes only. Consult a doctor.")

# ---------------- SIDEBAR ----------------
st.sidebar.title("Select Disease")
disease_option = st.sidebar.selectbox(
    "Choose Disease",
    ("Heart Disease", "Diabetes", "Eye Disease", "Graph Representation", "Data Table")
)

# ---------------- HEART DISEASE ----------------
# This section is heart disease prediction based on dataset averages and symptoms. Added more symptom inputs for better prediction.
if disease_option == "Heart Disease":
    st.header("Heart Disease Prediction")

    age = st.number_input("Age", 1, 120)
    bp = st.number_input("Blood Pressure")
    cholesterol = st.number_input("Cholesterol")
    chest_pain = st.selectbox("Chest Pain", ("Yes", "No"))
    fatigue = st.selectbox("Fatigue", ("Yes", "No"))

    if st.button("Predict Heart Disease"):
        avg_bp = data["Blood Pressure"].mean() if "Blood Pressure" in data else 120
        avg_chol = data["Cholesterol"].mean() if "Cholesterol" in data else 200

        if bp > avg_bp or cholesterol > avg_chol or chest_pain == "Yes" or fatigue == "Yes":
            st.subheader("Prediction: High Risk of Heart Disease")
            st.write("Description: Values higher than dataset average.")
            st.write("Suggested Medicines: Aspirin, Beta Blockers (Consult Doctor)")
        else:
            st.subheader("Prediction: Low Risk")
            st.write("Description: Values within normal dataset range.")
            st.write("Suggested Medicines: Maintain healthy lifestyle.")

# ---------------- DIABETES ----------------
# This section is diabetes prediction based on dataset averages and symptoms. Added more symptom inputs for better prediction.
elif disease_option == "Diabetes":
    st.write("This is trial. Always consult a doctor.")
    st.header("Diabetes Prediction (Sugar Test)")

    glucose = st.number_input("Glucose Level")
    bmi = st.number_input("BMI")
    frequent_urination = st.selectbox("Frequent Urination", ("Yes", "No"))
    increased_thirst = st.selectbox("Increased Thirst", ("Yes", "No"))

    if st.button("Predict Diabetes"):
        avg_glucose = data["Glucose"].mean() if "Glucose" in data else 100
        avg_bmi = data["BMI"].mean() if "BMI" in data else 25

        if glucose > avg_glucose or bmi > avg_bmi or frequent_urination == "Yes" or increased_thirst == "Yes":
            st.subheader("Prediction: High Risk of Diabetes")
            st.write("Description: Higher than dataset average values.")
            st.write("Suggested Medicines: Metformin, Insulin (Consult Doctor)")
        else:
            st.subheader("Prediction: Low Risk")
            st.write("Description: Normal values.")
            st.write("Suggested Medicines: Healthy diet and exercise.")

# ---------------- EYE DISEASE ----------------
# Added more symptom inputs
elif disease_option == "Eye Disease":
    st.header("Eye Disease Prediction")

    vision = st.selectbox("Blurred Vision", ("Yes", "No"))
    redness = st.selectbox("Eye Redness", ("Yes", "No"))
    itching = st.selectbox("Eye Itching", ("Yes", "No"))
    dryness = st.selectbox("Eye Dryness", ("Yes", "No"))

    if st.button("Predict Eye Disease"):
        if vision == "Yes" or redness == "Yes" or itching == "Yes" or dryness == "Yes":
            st.subheader("Prediction: Possible Eye Disease")
            st.write("Description: Symptoms indicate possible issue.")
            st.write("Suggested Medicines: Eye Drops (Consult Doctor)")
        else:
            st.subheader("Prediction: Healthy Eyes")
            st.write("Description: No symptoms detected.")
            st.write("Suggested Medicines: None required.")


#--------------Graph Representation----------
elif disease_option=="Graph Representation":
    st.header("Graph Representation of Dataset")
    gender_option = st.selectbox("Select Gender", data['gender'].unique())
    filtered_df = data[data['gender'] == gender_option]

  
    if not filtered_df.empty:
        gender_disease = pd.crosstab(filtered_df['gender'], filtered_df['disease'])
        st.bar_chart(gender_disease)
    else:
        st.warning("No data available for selected filter")


# ---------------- DATA TABLE ----------------

# This part is show tha usage of dataset 
elif disease_option == "Data Table":
    st.header("Healthcare Dataset")
    disease=st.selectbox("Select disease type", data['disease'].unique())
    filtered_data = data[data['disease'] == disease]
    st.write("Filtered Data", filtered_data)

# This part is count which disease type are selected
    if disease in data['disease'].unique(): 
        #disease = st.selectbox("Select Disease", data['disease'].unique())
        #filtered_df = data[data['disease'] == disease]
        total_count = len(filtered_data)
        st.subheader(f"Total Persons : {total_count}")


# ---------------- FOOTER ----------------
st.write("-----------------------------------")
st.write("This is only a Machine prediction Don't rely on it completely. Always consult a doctor.")
