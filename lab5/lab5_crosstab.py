import pandas as pd
import matplotlib.pyplot as plt

print("--- Етап 3: Крос-табуляція (Cross-tabulation) ---")
# Завантаження датасету
data = pd.read_csv('credit_risk_dataset.csv').dropna()

# 1. Крос-табуляція: Мета кредиту (loan_intent) vs Статус (loan_status: 0 - ОK, 1 - Дефолт)
crosstab_count = pd.crosstab(data['loan_intent'], data['loan_status'])
print("1. Абсолютні значення (Кількість кредитів):")
print(crosstab_count)

# 2. Крос-табуляція у відсотках по рядках (реальний рівень ризику для кожної мети)
crosstab_percent = pd.crosstab(data['loan_intent'], data['loan_status'], normalize='index') * 100
print("\n2. Відносні значення (% ризикових кредитів за категорією):")
print(crosstab_percent.round(1))

# 3. Візуалізація результатів крос-табуляції (Стовпчикова діаграма)
crosstab_percent.plot(kind='bar', stacked=True, figsize=(10, 6), color=['#2ca02c', '#d62728'])

plt.title('Аналіз ризиків: Залежність між Метою кредиту та Статусом')
plt.xlabel('Мета кредиту (Loan Intent)')
plt.ylabel('Відсоток кредитів (%)')
plt.legend(['0 - Успішний кредит', '1 - Проблемний (Дефолт)'], loc='upper right')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()