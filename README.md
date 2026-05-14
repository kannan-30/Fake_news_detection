# 📰 Fake News Detection System

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-latest-orange.svg)](https://scikit-learn.org/)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Repository-black?logo=github)](https://github.com/kannan-30/Fake_news_detection)

A machine learning-based tool designed to classify news statements as Real or Fake. This project uses Natural Language Processing (NLP) techniques, specifically TF-IDF vectorization, and a Logistic Regression model to analyze text data and provide predictions.

---

## 🔗 Repository
Find the source code and contribute here:  
👉 [https://github.com/kannan-30/Fake_news_detection](https://github.com/kannan-30/Fake_news_detection)

---

## 🚀 Key Features

- **🔍 Text Analysis**: Uses TF-IDF (Term Frequency-Inverse Document Frequency) to convert text into numerical features.
- **🧠 Logistic Regression**: A robust classification model trained on the LIAR dataset.
- **📊 Evaluation Metrics**: Provides Accuracy and a detailed Classification Report (Precision, Recall, F1-Score).
- **🧪 Interactive CLI**: Allows users to input custom news statements and get real-time predictions.
- **🛠️ Modular Design**: Clean separation of concerns with dedicated modules for preprocessing, vectorization, training, and evaluation.

---

## 🏗️ Project Structure

```text
fake news detection/
├── data/
│   └── train.tsv           # Dataset used for training (LIAR format)
├── src/
│   ├── preprocess.py       # Data cleaning and label encoding
│   ├── vectorizer.py       # TF-IDF vectorization logic
│   ├── model.py            # Logistic Regression model definition
│   └── evaluate.py         # Performance evaluation logic
├── main.py                 # Primary entry point for training and testing
└── requirements.txt        # Project dependencies
```

---

## 📥 Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/kannan-30/Fake_news_detection.git
   cd Fake_news_detection
   ```

2. **Install dependencies**:
   It is recommended to use a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```

---

## 📊 Usage

### 1. Training and Evaluation
Run the main script to load the data, train the model, and display performance metrics:
```bash
python main.py
```

### 2. Live Prediction
After the evaluation, the script will prompt you to enter a news statement. Type your news and press `Enter` to see the classification results.

**Example Input:**
> "The sky is falling and the economy is collapsing tomorrow."

**Example Output:**
> 🔍 Prediction: false
> 🛑 This news is likely FAKE.

---

## ⚙️ Model Details

- **Dataset**: The system is designed to work with the **LIAR dataset** structure.
- **Labels**:
  - **Fake**: `false`, `pants-fire`, `barely-true`
  - **Real**: `true`, `mostly-true`, `half-true`
- **Algorithm**: Logistic Regression with a maximum of 1000 iterations for convergence.
- **Feature Extraction**: `TfidfVectorizer` with default parameters.

---

## ✍️ Author
**kannan-30**  
GitHub: [@kannan-30](https://github.com/kannan-30)

---

## 🛡️ Future Improvements

- [ ] Implement Deep Learning models (LSTM, BERT) for higher accuracy.
- [ ] Add support for multi-class classification (6-way LIAR labels).
- [ ] Develop a web interface (Flask/Streamlit) for easier access.
- [ ] Enhance preprocessing with NLTK/SpaCy for lemmatization and stop-word removal.

---

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.
