import streamlit as st
import pickle

# Load model
model = pickle.load(open("model.pkl","rb"))
vectorizer = pickle.load(open("vectorizer.pkl","rb"))

st.title("ReviewGuard - Fraudulent Review Detection")

review = st.text_input("Enter a product review")

if st.button("Check Review"):

    vec = vectorizer.transform([review])
    pred = model.predict(vec)[0]

    if pred == 1:
        st.error("Fraud Review Detected")
    else:
        st.success("Legitimate Review")