# Phishing Email Detector

A web app that classifies an email as phishing/spam or legitimate.

**Live demo:** PASTE_YOUR_APP_LINK

## Data
Kaggle phishing email dataset, 82,486 emails (408 duplicate rows removed).

## Method
TF-IDF (20,000 features) + Logistic Regression, 80/20 stratified split.

## Results
Accuracy: 98% on 16,416 test emails.
Missed phishing/spam: 104. False alarms: 145.

## Limitations
The data is old and comes from mixed sources, so accuracy on new
emails may be lower. English only.

## Tools
Python, pandas, scikit-learn, Streamlit
