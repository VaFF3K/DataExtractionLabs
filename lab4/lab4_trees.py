import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, recall_score, precision_score

print("--- Етап 1: Підготовка та очищення РЕАЛЬНИХ даних ---")
# Завантажуємо датасет
data = pd.read_csv('credit_risk_dataset.csv')

# Очищення: видаляємо рядки з пропущеними значеннями (NaN)
data_cleaned = data.dropna()
print(f"Початкова кількість записів: {len(data)}. Після очищення: {len(data_cleaned)}")

# Перетворення текстових категорій на числа (кодування)
# Дерево рішень потребує числових даних, тому перетворюємо колонки з текстом (напр. тип житла)
data_encoded = pd.get_dummies(data_cleaned, drop_first=True)

print("\n--- Етап 2: Побудова Дерева рішень ---")
# Розділяємо дані на вхідні ознаки (X) та цільову змінну (y - loan_status)
X = data_encoded.drop('loan_status', axis=1)
y = data_encoded['loan_status']

# Розділяємо набір на тренувальний (80%) та тестовий (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Ініціалізуємо та навчаємо модель (max_depth=5 допоможе уникнути перенавчання)
model = DecisionTreeClassifier(max_depth=5, random_state=42)
model.fit(X_train, y_train)

# Отримуємо передбачення для тестового набору
y_pred = model.predict(X_test)

# Оцінюємо ефективність моделі. 
# У обраному датасеті клас 1 зазвичай означає ризиковий кредит (дефолт)
accuracy = accuracy_score(y_test, y_pred)
recall = recall_score(y_test, y_pred, pos_label=1)
precision = precision_score(y_test, y_pred, pos_label=1)

print("Оцінка ефективності моделі на тестовій вибірці:")
print(f"Точність (Accuracy): {accuracy:.3f}")
print(f"Чутливість (Recall): {recall:.3f}")
print(f"Точність передбачення (Precision): {precision:.3f}")