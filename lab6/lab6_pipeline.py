import pandas as pd

print("--- ЗАПУСК КОНВЕЄРА ДАНИХ (ETL) ---")

# ==========================================
# ЕТАП 1: EXTRACT (Витягування даних)
# ==========================================
print("1. Extract: Завантаження сирих даних...")
# Завантаження даних в конвеєр 
raw_data = pd.read_csv('credit_risk_dataset.csv')
print(f"   Завантажено рядків: {len(raw_data)}")

# ==========================================
# ЕТАП 2: TRANSFORM (Перетворення даних)
# ==========================================
print("2. Transform: Виконання операцій перетворення...")

# Очищення даних (Видалення пропусків) 
transformed_data = raw_data.dropna().copy()

# Фільтрація (Видалення аномалій: залишаємо лише реалістичний вік та стаж) 
transformed_data = transformed_data[
    (transformed_data['person_age'] < 100) & 
    (transformed_data['person_emp_length'] < 60)
]

# Додавання нового стовпця (Збагачення) 
transformed_data['Income_Category'] = pd.cut(
    transformed_data['person_income'], 
    bins=[0, 30000, 70000, float('inf')], 
    labels=['Low', 'Medium', 'High']
)

# Створення нового розрахункового показника 
# Обчислюємо співвідношення кредиту до доходу у відсотках
transformed_data['Credit_Burden_Percent'] = (transformed_data['loan_amnt'] / transformed_data['person_income'] * 100).round(2)

# Групування та агрегація 
# Групуємо за метою кредиту і рахуємо середню суму та середню ставку 
aggregated_summary = transformed_data.groupby('loan_intent').agg({
    'loan_amnt': 'mean',
    'loan_int_rate': 'mean'
}).round(2).rename(columns={'loan_amnt': 'Avg_Loan_Amount', 'loan_int_rate': 'Avg_Interest_Rate'})

print(f"   Трансформацію завершено. Рядків після очищення: {len(transformed_data)}")

# ==========================================
# ЕТАП 3: LOAD (Завантаження/Збереження)
# ==========================================
print("3. Load: Збереження результатів...")
# Збереження очищеного датасету
transformed_data.to_csv('cleaned_credit_data.csv', index=False)
# Збереження агрегованої таблиці
aggregated_summary.to_csv('aggregated_loan_summary.csv')

print("--- КОНВЕЄР УСПІШНО ЗАВЕРШИВ РОБОТУ ---")
print("\n            --- РЕЗУЛЬТАТ АГРЕГАЦІЇ ---")
print(aggregated_summary)