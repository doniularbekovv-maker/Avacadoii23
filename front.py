import streamlit as st
import requests

api_url = 'http://127.0.0.1:8000/predict/'


st.title(' Prediction Bank Loan Status')
person_age = st.number_input('Person Age:', value=0)
person_gender = st.selectbox('Person Gender:', ('Male', 'Female'))
person_education = st.selectbox('Person Education:', ('Bachelor', 'Doctorate', 'High School', 'Master','Associate'))
person_income = st.number_input('Person Income:')
person_emp_exp = st.number_input('Person Employment Expense:', value=0)
person_home_ownership = st.selectbox('Person Home Ownership:',('OTHER', 'OWN', 'RENT', 'MORTGAGE'))
loan_amnt = st.number_input('Loan Amount:')
loan_intent = st.selectbox('Loan Amount:', ('EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE','DEBTCONSOLIDATION'))
loan_int_rate= st.number_input('Loan Amount Rate:')
loan_percent_income = st.number_input('Loan Amount Percent Income:')
cb_person_cred_hist_length = st.number_input('Person Credit History Length:')
credit_score = st.number_input('Credit Score:', value=0)
previous = st.selectbox('Previous:', ('Yes', 'No'))


data = {
    "person_age": person_age,
    "person_gender": person_gender,
    "person_education": person_education,
    "person_income": person_income,
    "person_emp_exp": person_emp_exp,
    "person_home_ownership": person_home_ownership,
    "loan_amnt": loan_amnt,
    "loan_intent": loan_intent,
    "loan_int_rate": loan_int_rate,
    "loan_percent_income": loan_percent_income,
    "cb_person_cred_hist_length": cb_person_cred_hist_length,
    "credit_score": credit_score,
    "previous_loan_defaults_on_file": previous
}


if st.button('Predict'):

    try:
        answer = requests.post(api_url, json=data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Result: {result.get('Prediction')}')
            #st.json()
        else:
            st.error(f'Error: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Failed to connect to API')