import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

print("--- Етап 4: Дистиляція шаблонів даних ---")
# Завантаження датасету
data = pd.read_csv('credit_risk_dataset.csv').dropna()

# Швидко відновлюємо кластери (щоб вони стали однією з ознак)
scaler = StandardScaler()
scaled_features = scaler.fit_transform(data[['person_age', 'person_income', 'loan_amnt']])
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
data['Cluster'] = kmeans.fit_predict(scaled_features)

# 1. Підготовка даних для машинного навчання
# Перетворюємо текст на числа (One-Hot)
X = pd.get_dummies(data.drop('loan_status', axis=1), drop_first=True)
y = data['loan_status']

# 2. Навчання Дерева рішень (ставимо обмеження щоб витягнути лише головні, найсильніші шаблони)
dt = DecisionTreeClassifier(max_depth=3, random_state=42)
dt.fit(X, y)

# 3. Дистиляція шаблонів (Витягуємо логічні правила)
print("\nВитягнуті базові шаблони (Правила прийняття рішень):")
tree_rules = export_text(dt, feature_names=list(X.columns))
print(tree_rules)

# 4. Аналіз важливості ознак (які фактори найбільше формують шаблон)
importances = dt.feature_importances_
feature_imp = pd.Series(importances, index=X.columns).sort_values(ascending=False).head(5)

print("\nТоп-5 факторів, що визначають ризиковий шаблон поведінки:")
print(feature_imp.round(3))

# Візуалізація
feature_imp.plot(kind='barh', color='purple', figsize=(9, 5))
plt.title('Дистиляція шаблонів: Топ-5 найважливіших ознак ризику')
plt.xlabel('Вага ознаки в шаблоні')
plt.gca().invert_yaxis() # Інвертуємо
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()