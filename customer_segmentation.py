# Task 3: Customer Segmentation using K-Means
# Author: Nandita Roy

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import plotly.express as px

# Sample Customer Data
data = {
    'Age':[19,21,23,24,30,35,40,45,50,55,60,65,70],
    'Annual Income (k$)':[15,16,17,18,20,25,30,35,40,45,50,60,70],
    'Spending Score (1-100)':[39,81,6,77,40,76,45,50,15,12,91,11,25]
}
df = pd.DataFrame(data)

# Normalize features
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)

# Elbow Method
wcss = [KMeans(n_clusters=i, n_init=10, random_state=0).fit(scaled_data).inertia_ for i in range(1,11)]
plt.figure(figsize=(8,5))
plt.plot(range(1,11), wcss, marker='o')
plt.title("Elbow Method for Optimal Clusters")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.show()

# Apply K-Means
kmeans = KMeans(n_clusters=3, n_init=10, random_state=0)
df['Cluster'] = kmeans.fit_predict(scaled_data)

# PCA for 2D visualization
pca = PCA(n_components=2)
components = pca.fit_transform(scaled_data)
df_pca = pd.DataFrame(components, columns=['PC1','PC2'])
df_pca['Cluster'] = df['Cluster']

# Plot Interactive Clusters
fig = px.scatter(df_pca, x='PC1', y='PC2', color='Cluster',
                 title="Customer Segments (PCA Visualization)")
fig.show()

# Analyze clusters
print(df.groupby('Cluster').mean())
