# L.PY

import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder

# -------------------------
# 1. Create Dataset
# -------------------------

data = {
    "ID": [1, 2, 3, 4, 5, 6],
    "Income": ["HIGH", "HIGH", "HIGH", "LOW", "LOW", "LOW"],
    "Credit_Score": ["GOOD", "GOOD", "POOR", "GOOD", "POOR", "POOR"],
    "Employment": ["EMP", "UNEMP", "EMP", "EMP", "UNEMP", "EMP"],
    "LoanApproval": [1, 1, 0, 1, 0, 0]   # Change if needed
}

df = pd.DataFrame(data)

# -------------------------
# 2. Encode Text Data
# -------------------------

le_income = LabelEncoder()
le_credit = LabelEncoder()
le_employment = LabelEncoder()

df["Income"] = le_income.fit_transform(df["Income"])
df["Credit_Score"] = le_credit.fit_transform(df["Credit_Score"])
df["Employment"] = le_employment.fit_transform(df["Employment"])

# -------------------------
# 3. Train Model
# -------------------------

X = df[["Income", "Credit_Score", "Employment"]]
y = df["LoanApproval"]

model = DecisionTreeClassifier()
model.fit(X, y)

# -------------------------
# 4. Predict For All Persons
# -------------------------

df["Predicted_LoanApproval"] = model.predict(X)

# Convert 1/0 to Approved/Rejected
df["Predicted_LoanApproval"] = df["Predicted_LoanApproval"].map({1: "Approved", 0: "Rejected"})

# -------------------------
# 5. Show Final Table
# -------------------------

print("\nFinal Loan Approval Table:\n")
print(df[["ID", "Predicted_LoanApproval"]])