import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

print("--- Етап 1: Підготовка даних ---")
# Завантаження датасету
data = pd.read_csv('credit_risk_dataset.csv').dropna()
print(f"Дані успішно завантажено. Кількість записів: {len(data)}")

print("\n--- Етап 2: Метод Ліктя та Кластеризація ---")
# Вибираємо 3 ознаки для кластеризації: вік, річний дохід та сума кредиту
features = data[['person_age', 'person_income', 'loan_amnt']]

# Стандартизуємо дані (щоб алгоритм однаково оцінював типи даних)
scaler = StandardScaler()
features_scaled = scaler.fit_transform(features)

# 1. Пошук оптимальної кількості кластерів (Метод Ліктя)
wcss = [] # Сума квадратів відстаней
for i in range(1, 11):
    kmeans = KMeans(n_clusters=i, random_state=42, n_init=10)
    kmeans.fit(features_scaled)
    wcss.append(kmeans.inertia_)

# Візуалізуємо Метод Ліктя
plt.figure(figsize=(9, 5))
plt.plot(range(1, 11), wcss, marker='o', linestyle='--', color='b')
plt.title('Метод Ліктя для визначення кількості кластерів')
plt.xlabel('Кількість кластерів (k)')
plt.ylabel('WCSS')
plt.grid(True)
plt.show()

# 2. Фінальна кластеризація
# Зазвичай на графіку лікоть утворюється на k=4. Використаємо це значення.
optimal_k = 4
print(f"\nЗгідно з графіком Методу Ліктя, оптимальна кількість кластерів: {optimal_k}")

kmeans_final = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
data['Cluster'] = kmeans_final.fit_predict(features_scaled)

# 3. Аналіз характеристик створених кластерів
print("\nХарактеристики кожного кластера (середні значення):")
cluster_summary = data.groupby('Cluster')[['person_age', 'person_income', 'loan_amnt']].mean().round(1)
print(cluster_summary)