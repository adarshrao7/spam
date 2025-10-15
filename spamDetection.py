import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import streamlit as st 

# Load data
data = pd.read_csv("spam.csv", encoding='latin1')

# Rename columns
data = data.rename(columns={'v1': 'Category', 'v2': 'Message'})

# Remove duplicates
data.drop_duplicates(inplace=True)

# Replace labels
data['Category'] = data['Category'].replace(['ham', 'spam'], ['Not spam', 'Spam'])

# Split features and labels
mess = data['Message']
cat = data['Category']

mess_train, mess_test, cat_train, cat_test = train_test_split(mess, cat, test_size=0.2, random_state=42)

# Vectorize text
cv = CountVectorizer(stop_words='english')
features_train = cv.fit_transform(mess_train)
features_test = cv.transform(mess_test)

# Train model
model = MultinomialNB()
model.fit(features_train, cat_train)

# Prediction function
def predict(message):
    input_message = cv.transform([message])
    result = model.predict(input_message)
    return result[0]

# Test
output = predict("Congratulations, you won a lottery!")
st.header('Spam detector')

input_mess=st.text_input('Enter Message Here')
if st.button('Validate'):
    output = predict(input_mess)
    if output == "Spam":
        st.error("🚨 Spam")
    else:
        st.success("✅ Not Spam")






