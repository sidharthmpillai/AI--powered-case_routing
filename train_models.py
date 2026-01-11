from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from scipy.sparse import hstack
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import pandas as pd
df: pd.DataFrame = pd.read_csv("cases.csv")
# -----------------------------
# BASIC PREPROCESSING (COMMON)
# -----------------------------

# Normalize text
df["description"] = df["description"].str.lower()

# Description length feature (used by SLA model)
df["desc_length"] = df["description"].apply(len)

# Target variable
y_priority = df["priority"]

le_dept = LabelEncoder()
df["dept_enc"] = le_dept.fit_transform(df["department"])

# TF-IDF for text
tfidf = TfidfVectorizer(
    max_features=1000,
    ngram_range=(1, 2)
)

X_text = df["description"]
X_tfidf = tfidf.fit_transform(X_text)

# Encode impact
le_impact = LabelEncoder()
df["impact_enc"] = le_impact.fit_transform(df["impact"])

# Combine text + impact
X_combined = hstack([
    X_tfidf,
    df[["impact_enc", "dept_enc"]].values
])

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X_combined, y_priority, test_size=0.2, random_state=42
)

# Train model
priority_model = LogisticRegression(max_iter=1000)
priority_model.fit(X_train, y_train)

print("Priority model trained successfully")

# Evaluate
y_pred = priority_model.predict(X_test)
print("Priority Model Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))


# ----------------------------------
# MODEL 2: SLA BREACH PREDICTION
# ----------------------------------

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.ensemble import RandomForestClassifier

sla_model = RandomForestClassifier(
    n_estimators=400,          # enough trees for stability
    max_depth=6,               # prevents memorizing noise
    min_samples_split=10,      # smooths random labels
    min_samples_leaf=5,        # reduces variance
    max_features="sqrt",       # decorrelates trees
    class_weight="balanced",   # handles SLA imbalance
    random_state=42,
    n_jobs=-1
)

# Target variable
y_sla = df["sla_breach"]

# Encode categorical features
le_priority = LabelEncoder()
le_dept = LabelEncoder()
le_impact = LabelEncoder()

df["priority_enc"] = le_priority.fit_transform(df["priority"])
df["dept_enc"] = le_dept.fit_transform(df["department"])
df["impact_enc"] = le_impact.fit_transform(df["impact"])
df["priority_length_interaction"] = df["priority_enc"] * df["desc_length"]

# Feature set for SLA model
X_sla = df[[
    "priority_enc",
    "impact_enc",
    "dept_enc",
    "desc_length"
]]

# Train-test split
X_train_sla, X_test_sla, y_train_sla, y_test_sla = train_test_split(
    X_sla, y_sla, test_size=0.2, random_state=42
)

# Train model
max_iter=1000,
class_weight="balanced"

sla_model.fit(X_train_sla, y_train_sla)

print("SLA breach model trained successfully")

# Evaluate
y_pred_sla = sla_model.predict(X_test_sla)

print("SLA Model Accuracy:", accuracy_score(y_test_sla, y_pred_sla))
print(classification_report(y_test_sla, y_pred_sla))

import joblib
import os

os.makedirs("models", exist_ok=True)

# Save models
joblib.dump(priority_model, "models/priority_model.pkl")
joblib.dump(sla_model, "models/sla_model.pkl")

# Save encoders
joblib.dump({
    "priority_encoder": le_priority,
    "impact_encoder": le_impact,
    "dept_encoder": le_dept
}, "models/encoders.pkl")

print("Models and encoders saved successfully")
