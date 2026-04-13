import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

print("--- Етап 3: Кластеризація К-середніх (K-Means) ---")

# Завантажуємо дані та видаляємо порожні рядки
data = pd.read_csv('credit_risk_dataset.csv').dropna()

# Вибираємо колонки віку та доходу для кластеризації
X_cluster = data[['person_age', 'person_income']].copy()

# Фільтруємо екстремальні викиди (залишаємо дохід до 200 тис. і вік до 80)
X_cluster = X_cluster[(X_cluster['person_age'] < 80) & (X_cluster['person_income'] < 200000)]

# Визначаємо кількість кластерів. Візьмемо k=3 (наприклад: низький, середній, високий дохід)
k = 3
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
kmeans.fit(X_cluster)

# Отримуємо мітки кластерів та координати центроїдів
labels = kmeans.labels_
centroids = kmeans.cluster_centers_

# Вивід результатів для аналізу
print("\nАналіз отриманих кластерів (Центроїди):")
for i, centroid in enumerate(centroids):
    print(f"Кластер {i}: Середній вік ~ {int(centroid[0])} років, Середній дохід ~ {int(centroid[1])} $")

# Візуалізація результатів кластеризації
plt.figure(figsize=(10, 6))
# Малюємо точки клієнтів
plt.scatter(X_cluster['person_age'], X_cluster['person_income'], c=labels, cmap='viridis', alpha=0.5, label='Клієнти')
# Малюємо центроїди
plt.scatter(centroids[:, 0], centroids[:, 1], c='red', marker='X', s=200, linewidths=3, label='Центроїди')

plt.title('Кластеризація клієнтів (Вік vs Дохід)')
plt.xlabel('Вік (років)')
plt.ylabel('Річний дохід ($)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()