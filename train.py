import pandas as pd
import pickle
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN

df = pd.read_csv('traffic_data.csv')
X = df[['speed', 'volume']]


scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = DBSCAN(eps=0.5, min_samples=5)
clusters = model.fit_predict(X_scaled)


df['Cluster'] = clusters

with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)

df.to_csv("clustered_traffic.csv", index=False)