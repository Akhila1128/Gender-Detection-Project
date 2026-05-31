import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
Data = pd.read_csv('gender_dataset.csv')

# Input and Output
X = Data['name']
y = Data['gender']

# Convert names into numerical vectors
cv = CountVectorizer()
X_vector = cv.fit_transform(X)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X_vector,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = MultinomialNB()
model.fit(X_train, y_train)

# Prediction
prediction = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, prediction)
print('Accuracy:', accuracy)

# Save model and vectorizer
joblib.dump(model, 'model.pkl')
joblib.dump(cv, 'vectorizer.pkl')

print('Model Saved Successfully')