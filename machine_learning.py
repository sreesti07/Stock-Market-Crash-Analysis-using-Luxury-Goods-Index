import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

# Optional advanced model
try:
    from xgboost import XGBClassifier
    xgb_available = True
except:
    xgb_available = False

# ==============================================
# 1. Load Dataset
# ==============================================

df = pd.read_csv("C:/Users/srees/OneDrive/Documents/Stock_market/stock_analysis_data_updated.csv")

print("Dataset Shape:", df.shape)
print(df.head())


# ==============================================
# 2. Feature Selection
# ==============================================

features = [
    "daily_return",
    "volatility_7d",
    "moving_avg_7",
    "MA30",
    "Volume",
    "monthly_change",
    "Yearly_Change"

]

X = df[features]

y = df["crash_flag"]


# ==============================================
# 3. Handle Missing Values
# ==============================================

X = X.fillna(method="ffill")
X = X.fillna(method="bfill")


# ==============================================
# 4. Train Test Split
# ==============================================

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))


# ==============================================
# 5. Logistic Regression Model
# ==============================================

print("\nTraining Logistic Regression Model")

log_model = LogisticRegression(max_iter=1000)
log_model.fit(X_train, y_train)

log_pred = log_model.predict(X_test)

print("\nLogistic Regression Results")
print("Accuracy:", accuracy_score(y_test, log_pred))
print(classification_report(y_test, log_pred))


# ==============================================
# 6. Random Forest Model
# ==============================================

print("\nTraining Random Forest Model")

rf_model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_pred = rf_model.predict(X_test)

print("\nRandom Forest Results")
print("Accuracy:", accuracy_score(y_test, rf_pred))
print(classification_report(y_test, rf_pred))


# ==============================================
# 7. XGBoost Model (Optional but powerful)
# ==============================================

if xgb_available:

    print("\nTraining XGBoost Model")

    xgb_model = XGBClassifier(
        n_estimators=200,
        learning_rate=0.05,
        max_depth=6
    )

    xgb_model.fit(X_train, y_train)

    xgb_pred = xgb_model.predict(X_test)

    print("\nXGBoost Results")
    print("Accuracy:", accuracy_score(y_test, xgb_pred))
    print(classification_report(y_test, xgb_pred))


# ==============================================
# 8. Feature Importance (Random Forest)
# ==============================================

importance = rf_model.feature_importances_

importance_df = pd.DataFrame({
    "Feature": features,
    "Importance": importance
})

importance_df = importance_df.sort_values(by="Importance", ascending=False)

print("\nFeature Importance")
print(importance_df)

plt.figure(figsize=(8,5))
plt.barh(importance_df["Feature"], importance_df["Importance"])
plt.title("Feature Importance for Crash Prediction")
plt.xlabel("Importance")
plt.ylabel("Feature")
plt.gca().invert_yaxis()
plt.show()


# ==============================================
# 9. Crash Probability Prediction
# ==============================================

df["crash_prediction"] = rf_model.predict(X)

df["crash_probability"] = rf_model.predict_proba(X)[:,1]


# ==============================================
# 10. Export Predictions for Power BI
# ==============================================

df.to_csv("ml_crash_predictions.csv", index=False)

print("\nPrediction file saved: ml_crash_predictions.csv")


# ==============================================
# 11. Confusion Matrix
# ==============================================

cm = confusion_matrix(y_test, rf_pred)

print("\nConfusion Matrix")
print(cm)

plt.figure(figsize=(6,4))
plt.imshow(cm, cmap="Blues")
plt.title("Confusion Matrix")
plt.colorbar()

plt.xlabel("Predicted")
plt.ylabel("Actual")

for i in range(len(cm)):
    for j in range(len(cm)):
        plt.text(j, i, cm[i, j], ha="center", va="center")

plt.show()


# ==============================================
# 12. Model Comparison Summary
# ==============================================

summary = pd.DataFrame({
    "Model": ["Logistic Regression", "Random Forest"],
    "Accuracy": [
        accuracy_score(y_test, log_pred),
        accuracy_score(y_test, rf_pred)
    ]
})

print("\nModel Comparison")
print(summary)

print("\nMachine Learning Pipeline Completed Successfully")