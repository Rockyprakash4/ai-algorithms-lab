
#install required libraries
# pip install pandas scikit-learn matplotlib

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Create customer dataset
data = {
    "Annual_Income": [
        15, 18, 20, 22, 25,
        30, 35, 40, 45, 50,
        55, 60, 65, 70, 75,
        80, 85, 90, 95, 100
    ],

    "Spending_Score": [
        80, 75, 85, 70, 90,
        60, 65, 55, 50, 45,
        40, 35, 30, 25, 20,
        15, 10, 20, 15, 10
    ]
}

# Convert into DataFrame
df = pd.DataFrame(data)

# Select features
X = df[["Annual_Income", "Spending_Score"]]

# Standardize data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Create K-Means model
model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

# Train model and assign clusters
df["Cluster"] = model.fit_predict(X_scaled)

# Display results
print("===== CUSTOMER SEGMENTATION =====")

print(df)

# Display cluster information
print("\nCustomer Groups:")

for cluster in sorted(df["Cluster"].unique()):

    print("\nCluster:", cluster)

    customers = df[df["Cluster"] == cluster]

    print(customers)

# Visualize clusters
plt.figure(figsize=(8, 5))

plt.scatter(
    df["Annual_Income"],
    df["Spending_Score"],
    c=df["Cluster"],
    s=100
)

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")

plt.title("Customer Segmentation Using K-Means")

plt.show()
