<<<<<<< HEAD
from sklearn.metrics import classification_report, accuracy_score

def evaluate_model(model, X_test, y_test, label_encoder):
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, target_names=label_encoder.classes_)
    return acc, report
=======
from sklearn.metrics import classification_report, accuracy_score

def evaluate_model(model, X_test, y_test, label_encoder):
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, target_names=label_encoder.classes_)
    return acc, report
>>>>>>> 1b9b8ee823f3ecd6263a63cb91af4e8b50f1ad2a
