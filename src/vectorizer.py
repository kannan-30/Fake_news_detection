<<<<<<< HEAD
from sklearn.feature_extraction.text import TfidfVectorizer

def vectorize_text(statements, max_features=5000):
    tfidf = TfidfVectorizer(stop_words='english', max_features=max_features)
    X = tfidf.fit_transform(statements).toarray()
    return X, tfidf
=======
from sklearn.feature_extraction.text import TfidfVectorizer

def vectorize_text(statements, max_features=5000):
    tfidf = TfidfVectorizer(stop_words='english', max_features=max_features)
    X = tfidf.fit_transform(statements).toarray()
    return X, tfidf
>>>>>>> 1b9b8ee823f3ecd6263a63cb91af4e8b50f1ad2a
