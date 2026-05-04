#import your other libraries here
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


class Clustering:
    def __init__(self, file_path):  # DO NOT modify this line
        # Add other parameters if needed
        self.file_path = file_path
        self.df = None  # parameter for loading csv
        self.scaler = None
        self.X_scaled = None
        self.feature_cols = ['cap-color-rate', 'stalk-color-above-ring-rate']

    def Q1(self): # DO NOT modify this line
        """
        Step1-4
            1. Load the CSV file.
            2. Choose edible mushrooms only.
            3. Only the variables below have been selected to describe the distinctive
               characteristics of edible mushrooms:
               'cap-color-rate','stalk-color-above-ring-rate'
            4. Provide a proper data preprocessing as follows:
                - Fill missing with mean
                - Standardize variables with Standard Scaler
        """
        self.df = pd.read_csv(self.file_path)
        edible = self.df[self.df['label'] == 'e'].copy()
        X = edible[self.feature_cols].copy()
        X = X.fillna(X.mean())
        self.scaler = StandardScaler()
        self.X_scaled = self.scaler.fit_transform(X)
        return self.X_scaled.shape

    def Q2(self): # DO NOT modify this line
        """
        Step5-6
            5. K-means clustering with 5 clusters (n_clusters=5, random_state=0, n_init='auto')
            6. Show the maximum centroid of 2 features ('cap-color-rate' and 'stalk-color-above-ring-rate') in 2 digits.
        """
        if self.X_scaled is None:
            self.Q1()
        kmeans = KMeans(n_clusters=5, random_state=0, n_init='auto').fit(self.X_scaled)
        centroids = kmeans.cluster_centers_
        max_centroid = np.round(np.max(centroids, axis=0), 2)
        return max_centroid

    def Q3(self): # DO NOT modify this line
        """
        Step7
            7. Convert the centroid value to the original scale, and show the minimum centroid of 2 features in 2 digits.
        """
        if self.X_scaled is None:
            self.Q1()
        kmeans = KMeans(n_clusters=5, random_state=0, n_init='auto').fit(self.X_scaled)
        centroids_scaled = kmeans.cluster_centers_
        centroids_original = self.scaler.inverse_transform(centroids_scaled)
        min_centroid = np.round(np.min(centroids_original, axis=0), 2)
        return min_centroid
