# 📧 Spam Detection App

A simple **machine learning web app** built using **Python, Scikit-learn, and Streamlit** to classify messages as **Spam** or **Not Spam**.

---

## 🚀 Features

* Detects whether a message is **Spam** or **Not Spam** using a **Naive Bayes classifier**
* Uses **Bag of Words (CountVectorizer)** for text feature extraction
* Provides an **interactive web interface** with Streamlit
* Allows users to input messages and instantly get predictions

---

## 🧠 Model Overview

The project uses:

* **CountVectorizer** for converting text into numerical vectors
* **Multinomial Naive Bayes** for spam classification
* **Train/Test split** (80/20) for model evaluation

---

## 📁 Project Structure

```
├── spamDetection.py     # Main Streamlit app file
├── spam.csv             # Dataset file
└── README.md            # Project documentation
```

---

## ⚙️ Installation and Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/spam-detection.git
cd spam-detection
```

### 2️⃣ Install Dependencies

Make sure you have Python 3.x installed. Then run:

```bash
pip install -r requirements.txt
```

If you don’t have a `requirements.txt`, install manually:

```bash
pip install pandas scikit-learn streamlit
```

### 3️⃣ Run the App

```bash
streamlit run spamDetection.py
```

### 4️⃣ Open in Browser

Streamlit will display a local URL, typically:

```
http://localhost:8501
```

Open it in your browser to use the app.

---

## 📊 Dataset

The dataset used (`spam.csv`) contains labeled SMS messages.

* `v1`: Category (`ham` or `spam`)
* `v2`: Message text

Preprocessing steps include:

* Renaming columns
* Removing duplicates
* Replacing `ham/spam` with `Not spam/Spam`
* Vectorizing text messages

---

## 🧩 Example Usage

**Input:**

> “Congratulations! You’ve won a free vacation!”

**Output:**
🚨 **Spam**

**Input:**

> “Hey, are we still meeting tomorrow?”

**Output:**
✅ **Not Spam**

---

## 💡 Future Improvements

* Add accuracy and performance metrics
* Use TF-IDF vectorizer for better results
* Include model saving/loading with `pickle`
* Enhance UI with message history

---

## 👨‍💻 Author

**Adarsh Rao**
📫 [GitHub](https://github.com/your-username) | ✉️ [Email](mailto:your-email@example.com)

---
