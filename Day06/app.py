#!/usr/bin/env python
# coding: utf-8

# In[2]:


# Import required libraries
import streamlit as st
import pandas as pd
import pickle

# Set the page title
st.title("Student Outcome Prediction")
st.write("Predict whether a student will Dropout, Graduate, or remain Enrolled.")

# Load the saved model
with open("student_model.pkl", "rb") as file:
    saved_data = pickle.load(file)

model = saved_data["model"]
columns = saved_data["columns"]
medians = saved_data["medians"]

# Load the dataset to get feature names and example values
df = pd.read_csv("LAB75.csv", sep=";")
X = df.drop(columns=["Target"])

# Create a form for student details
st.subheader("Enter Student Details")

with st.form("student_form"):
    inputs = {}

    # Create an input field for every original feature
    for col in X.columns:
        if pd.api.types.is_numeric_dtype(X[col]):
            default = float(X[col].median())
            inputs[col] = st.number_input(
                col,
                value=default
            )
        else:
            options = X[col].dropna().unique().tolist()

            if options:
                inputs[col] = st.selectbox(col, options)
            else:
                inputs[col] = ""

    submitted = st.form_submit_button("Predict Outcome")

# Make a prediction when the form is submitted
if submitted:
    new_data = pd.DataFrame([inputs])

    # Convert categorical fields into numeric columns
    new_data = pd.get_dummies(new_data, dtype=int)

    # Match the exact training feature columns
    new_data = new_data.reindex(
        columns=columns,
        fill_value=0
    )

    # Fill missing values using saved training medians
    new_data = new_data.fillna(pd.Series(medians))

    # Predict the student outcome
    prediction = model.predict(new_data)[0]

    # Display the result
    st.success(f"Predicted Student Outcome: {prediction}")


# In[ ]:





# In[ ]:




