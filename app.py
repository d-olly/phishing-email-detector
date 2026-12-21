import joblib
import streamlit as st

model = joblib.load("model.joblib")
vectorizer = joblib.load("vectorizer.joblib")

st.title("Phishing Email Detector")
text = st.text_area("Paste an email here", height=200)

if st.button("Check") and text.strip():
    p = model.predict_proba(vectorizer.transform([text]))[0, 1]
    if p >= 0.5:
        st.error(f"Likely phishing or spam ({p:.0%})")
    else:
        st.success(f"Likely legitimate ({1 - p:.0%})")
