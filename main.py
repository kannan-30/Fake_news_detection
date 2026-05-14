<<<<<<< HEAD
from sklearn.model_selection import train_test_split
from src.preprocess import load_and_clean_data, encode_labels
from src.vectorizer import vectorize_text
from src.model import train_model
from src.evaluate import evaluate_model

def main():
    # Load data
    df = load_and_clean_data("data/train.tsv")
    df, label_encoder = encode_labels(df)

    # TF-IDF vectorization
    X, tfidf = vectorize_text(df['statement'])
    y = df['label_encoded']

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train model
    model = train_model(X_train, y_train)

    # Evaluate model
    accuracy, report = evaluate_model(model, X_test, y_test, label_encoder)

    print(f"\n✅ Accuracy: {accuracy:.4f}")
    print("\n📄 Classification Report:\n", report)

    # --- User Input Prediction ---
    print("\n🧪 Test your own news statement!")
    custom_input = input("Enter a news statement: ")

    # Transform using same TF-IDF vectorizer
    custom_tfidf = tfidf.transform([custom_input])

    # Predict label
    custom_pred = model.predict(custom_tfidf)

    # Decode label back to original string
    predicted_label = label_encoder.inverse_transform(custom_pred)

    print(f"🔍 Prediction: {predicted_label[0]}")

    # Optional: Classify as Fake or Real
    fake_labels = ['false', 'pants-fire', 'barely-true']
    if predicted_label[0] in fake_labels:
        print("🛑 This news is likely FAKE.")
    else:
        print("✅ This news is likely REAL.")

if __name__ == "__main__":
    main()
=======
from sklearn.model_selection import train_test_split
from src.preprocess import load_and_clean_data, encode_labels
from src.vectorizer import vectorize_text
from src.model import train_model
from src.evaluate import evaluate_model

def main():
    # Load data
    df = load_and_clean_data("data/train.tsv")
    df, label_encoder = encode_labels(df)

    # TF-IDF vectorization
    X, tfidf = vectorize_text(df['statement'])
    y = df['label_encoded']

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train model
    model = train_model(X_train, y_train)

    # Evaluate model
    accuracy, report = evaluate_model(model, X_test, y_test, label_encoder)

    print(f"\n✅ Accuracy: {accuracy:.4f}")
    print("\n📄 Classification Report:\n", report)

    # --- User Input Prediction ---
    print("\n🧪 Test your own news statement!")
    custom_input = input("Enter a news statement: ")

    # Transform using same TF-IDF vectorizer
    custom_tfidf = tfidf.transform([custom_input])

    # Predict label
    custom_pred = model.predict(custom_tfidf)

    # Decode label back to original string
    predicted_label = label_encoder.inverse_transform(custom_pred)

    print(f"🔍 Prediction: {predicted_label[0]}")

    # Optional: Classify as Fake or Real
    fake_labels = ['false', 'pants-fire', 'barely-true']
    if predicted_label[0] in fake_labels:
        print("🛑 This news is likely FAKE.")
    else:
        print("✅ This news is likely REAL.")

if __name__ == "__main__":
    main()
>>>>>>> 1b9b8ee823f3ecd6263a63cb91af4e8b50f1ad2a
