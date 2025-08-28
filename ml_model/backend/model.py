import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import difflib

# ---------------- Load dataset ----------------
# ✅ Automatically load from same folder as this file
file_path = os.path.join(os.path.dirname(__file__), "training_data.csv")
data = pd.read_csv(file_path)

# Drop empty column if exists
if "Unnamed: 133" in data.columns:
    data = data.drop("Unnamed: 133", axis=1)

# Features and Target
X = data.drop("prognosis", axis=1)
y = data["prognosis"]

# ---------------- Train/Test Split ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------- Train Model ----------------
model = RandomForestClassifier(n_estimators=300, random_state=42)
model.fit(X_train, y_train)

# ---------------- Evaluate ----------------
y_pred = model.predict(X_test)
print("✅ Accuracy on test data:", accuracy_score(y_test, y_pred))

# ---------------- Severity Mapping ----------------
severity_dict = {
    "Fungal infection": "Mild",
    "Allergy": "Mild",
    "GERD": "Moderate",
    "Chronic cholestasis": "Severe",
    "Drug Reaction": "Moderate",
    "Peptic ulcer diseae": "Severe",
    "AIDS": "Severe",
    "Diabetes ": "Severe",
    "Gastroenteritis": "Moderate",
    "Bronchial Asthma": "Moderate",
    "Hypertension ": "Severe",
    "Migraine": "Moderate",
    "Cervical spondylosis": "Moderate",
    "Paralysis (brain hemorrhage)": "Severe",
    "Jaundice": "Severe",
    "Malaria": "Severe",
    "Chicken pox": "Moderate",
    "Dengue": "Severe",
    "Typhoid": "Severe",
    "hepatitis A": "Severe",
    "Hepatitis B": "Severe",
    "Hepatitis C": "Severe",
    "Hepatitis D": "Severe",
    "Hepatitis E": "Severe",
    "Alcoholic hepatitis": "Severe",
    "Tuberculosis": "Severe",
    "Common Cold": "Mild",
    "Pneumonia": "Severe",
    "Dimorphic hemmorhoids(piles)": "Moderate",
    "Heart attack": "Severe",
    "Varicose veins": "Moderate",
    "Hypothyroidism": "Moderate",
    "Hyperthyroidism": "Moderate",
    "Hypoglycemia": "Moderate",
    "Osteoarthristis": "Moderate",
    "Arthritis": "Moderate",
    "(vertigo) Paroymsal  Positional Vertigo": "Moderate",
    "Acne": "Mild",
    "Urinary tract infection": "Moderate",
    "Psoriasis": "Moderate",
    "Impetigo": "Mild"
}

# ---------------- Symptom Expansions ----------------
symptom_expansions = {
    "fever": ["high_fever", "mild_fever"],
    "cold": ["chills", "continuous_sneezing"],
    "cough": ["cough", "phlegm"],
    "pain": ["abdominal_pain", "chest_pain", "back_pain"],
    "headache": ["headache", "migraine"]
}

# ---------------- Prediction Function ----------------
def predict_from_text(symptom_text):
    typed_symptoms = [s.strip().lower() for s in symptom_text.split(",")]

    # Initialize all symptoms as 0
    user_input = {symptom: 0 for symptom in X.columns}

    for s in typed_symptoms:
        expanded = []

        # Expansion mapping
        if s in symptom_expansions:
            expanded.extend(symptom_expansions[s])
        else:
            # Fuzzy match with dataset columns
            match = difflib.get_close_matches(s, X.columns, n=1, cutoff=0.75)
            if match:
                expanded.append(match[0])

        # Mark recognized symptoms
        for e in expanded:
            if e in user_input:
                user_input[e] = 1

    # Predict
    input_data = pd.DataFrame([user_input])
    probabilities = model.predict_proba(input_data)[0]
    disease_probs = sorted(
        zip(model.classes_, probabilities), key=lambda x: x[1], reverse=True
    )
    top3 = disease_probs[:3]

    results = []
    for disease, prob in top3:
        severity = severity_dict.get(disease, "Unknown")
        results.append({
            "Disease": disease,
            "Probability": round(prob * 100, 2),
            "Severity": severity
        })
    return results

# ---------------- Run Example ----------------
if __name__ == "__main__":
    user_symptoms_text = input("Enter your symptoms (comma separated): ")
    predictions = predict_from_text(user_symptoms_text)

    print("\n🔮 Top 3 Predictions:")
    for p in predictions:
        print(p)
# ---------------- Run Example ----------------
if __name__ == "__main__":
    user_symptoms_text = input("Enter your symptoms (comma separated): ")
    predictions = predict_from_text(user_symptoms_text)

    print("\n🔮 Top 3 Predictions:")
    for p in predictions:
        print(p)


# ---------------- Wrappers for Flask ----------------
def predict_from_symptoms(symptom_list):
    """Takes a list of symptoms and returns top 3 predictions"""
    symptom_text = ",".join(symptom_list)
    return predict_from_text(symptom_text)

def get_all_symptoms():
    """Return all possible symptoms (from dataset columns)"""
    return list(X.columns)
