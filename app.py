import streamlit as st
import pandas as pd
import joblib

model = joblib.load("best_model.pkl")

st.title("Bank Marketing Prediction")

st.write("Enter customer information:")

age = st.slider("Age", 18, 100, 30)
job = st.selectbox("Job", ["admin.", "blue-collar", "technician", "services", "management", "retired", "student", "self-employed", "unemployed", "entrepreneur", "housemaid", "unknown"])
marital = st.selectbox("Marital Status", ["married", "single", "divorced"])
education = st.selectbox("Education", ["basic.9y", "high.school", "university.degree", "professional.course", "basic.4y", "basic.6y", "unknown"])
default = st.selectbox("Default", ["no", "yes", "unknown"])
housing = st.selectbox("Housing Loan", ["yes", "no", "unknown"])
loan = st.selectbox("Personal Loan", ["yes", "no", "unknown"])
contact = st.selectbox("Contact", ["cellular", "telephone"])
month = st.selectbox("Month", ["may","jun","jul","aug","oct","nov","dec","mar","apr","sep"])
day_of_week = st.selectbox("Day", ["mon","tue","wed","thu","fri"])
duration = st.number_input("Call Duration", 0, 5000, 100)
campaign = st.number_input("Campaign Contacts", 1, 50, 1)
pdays = st.number_input("Days since last contact", -1, 999, 999)
previous = st.number_input("Previous contacts", 0, 50, 0)
poutcome = st.selectbox("Previous Outcome", ["nonexistent", "failure", "success"])
emp_var_rate = st.number_input("Emp Var Rate", -5.0, 5.0, 1.1)
cons_price_idx = st.number_input("Consumer Price Index", 90.0, 100.0, 93.0)
cons_conf_idx = st.number_input("Consumer Confidence Index", -60.0, 0.0, -40.0)
euribor3m = st.number_input("Euribor 3m", 0.0, 10.0, 4.0)
nr_employed = st.number_input("Number Employed", 4000.0, 6000.0, 5200.0)

if st.button("Predict"):
    data = pd.DataFrame([{
        "age": age,
        "job": job,
        "marital": marital,
        "education": education,
        "default": default,
        "housing": housing,
        "loan": loan,
        "contact": contact,
        "month": month,
        "day_of_week": day_of_week,
        "duration": duration,
        "campaign": campaign,
        "pdays": pdays,
        "previous": previous,
        "poutcome": poutcome,
        "emp.var.rate": emp_var_rate,
        "cons.price.idx": cons_price_idx,
        "cons.conf.idx": cons_conf_idx,
        "euribor3m": euribor3m,
        "nr.employed": nr_employed
    }])

    prediction = model.predict(data)[0]

    if prediction == 1:
        st.success("Client WILL subscribe ✅")
    else:
        st.error("Client will NOT subscribe ❌")