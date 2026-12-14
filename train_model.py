import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Membaca dataset
df = pd.read_csv("data/Sample - Superstore.csv", encoding="latin1")

# 2. Membuat target Profit_Status
df["Profit_Status"] = df["Profit"].apply(
    lambda x: "Menguntungkan" if x > 0 else "Merugi"
)

# 3. Membuat fitur Order_Month
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Order_Month"] = df["Order Date"].dt.month

# 4. Menentukan fitur
fitur_numerik = ["Sales", "Quantity", "Discount", "Order_Month"]

fitur_kategorikal = [
    "Category", "Sub-Category", "Segment", "Region", "Ship Mode"
]

fitur = fitur_numerik + fitur_kategorikal

X = df[fitur]
y = df["Profit_Status"]

# 5. Membagi data training dan testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 6. Membuat preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("numerik", StandardScaler(), fitur_numerik),
        (
            "kategori",
            OneHotEncoder(handle_unknown="ignore"),
            fitur_kategorikal
        )
    ]
)

# 7. Membuat pipeline Gradient Boosting
deployment_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", GradientBoostingClassifier(random_state=42))
])

# 8. Melatih model
deployment_pipeline.fit(X_train, y_train)

# 9. Evaluasi model
y_pred = deployment_pipeline.predict(X_test)

print("Akurasi:", accuracy_score(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# 10. Menyimpan model
os.makedirs("models", exist_ok=True)

model_path = "models/gradient_boosting_pipeline.pkl"
joblib.dump(deployment_pipeline, model_path)

print("\nModel berhasil dilatih dan disimpan!")
print("Lokasi:", model_path)
