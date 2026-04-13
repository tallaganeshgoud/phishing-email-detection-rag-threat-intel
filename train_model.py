import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Sample training data (you can replace this with your real dataset)
emails = [
    "Urgent action required: Your account has been suspended. Click to verify.",
    "Your bank password has been compromised. Click the link below.",
    "Congratulations! You've won a free cruise. Claim now!",
    "Weekly team meeting at 3 PM. Join using Zoom.",
    "Please review the attached report and respond.",
    "Here's the invoice for your last purchase.",
]

labels = [1, 1, 1, 0, 0, 0]  # 1 = phishing, 0 = legitimate

# Vectorize the emails
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(emails)

# Train the model
model = LogisticRegression()
model.fit(X, labels)

# Save model and vectorizer
joblib.dump(model, 'model_files/phishing_model.pkl')
joblib.dump(vectorizer, 'model_files/vectorizer.pkl')

print("✅ Model and vectorizer saved to model_files/")
