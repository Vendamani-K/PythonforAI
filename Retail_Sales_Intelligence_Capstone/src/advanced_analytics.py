
import pandas as pd

from sklearn.ensemble import IsolationForest
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from data_loader import load_dataset


def perform_clustering():

    # Load cleaned dataset
    df = load_dataset()

    # Select numerical features
    features = df[["Sales", "Profit", "Quantity"]]

    # Scale the features
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    # Apply K-Means clustering
    kmeans = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    df["Cluster"] = kmeans.fit_predict(scaled_features)

    # Display cluster distribution
    print("\n========== CLUSTER DISTRIBUTION ==========")

    print(df["Cluster"].value_counts().sort_index())

    # Analyze cluster characteristics
    cluster_analysis = (
        df.groupby("Cluster")[["Sales", "Profit", "Quantity"]]
        .mean()
        .round(2)
    )

    print("\n========== CLUSTER CHARACTERISTICS ==========")

    print(cluster_analysis)

    print("\nK-Means clustering completed successfully!")


def detect_anomalies():

    # Load cleaned dataset
    df = load_dataset()

    # Select numerical features
    features = df[["Sales", "Profit", "Quantity"]]

    # Scale the features
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)

    # Initialize Isolation Forest
    model = IsolationForest(
        contamination=0.02,
        random_state=42
    )

    # Predict anomalies
    df["Anomaly"] = model.fit_predict(scaled_features)

    # Separate normal and unusual records
    anomalies = df[df["Anomaly"] == -1]
    normal_records = df[df["Anomaly"] == 1]

    print("\n========== ANOMALY DETECTION RESULTS ==========")

    print("Total Records:", len(df))
    print("Normal Records:", len(normal_records))
    print("Anomalies Detected:", len(anomalies))

    print("\n========== DETECTED ANOMALIES ==========")

    print(
        anomalies[
            ["Order Date", "Category", "Sub-Category",
             "Sales", "Profit", "Quantity"]
        ].head(10).to_string(index=False)
    )

    # Save anomaly records
    anomalies.to_csv("detected_anomalies.csv", index=False)

    print("\nAnomaly records saved to detected_anomalies.csv")

    print("\nAnomaly detection completed successfully!")
    
if __name__ == "__main__":
    perform_clustering()
    detect_anomalies()
