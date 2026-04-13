import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

print("--- Етап 4: Асоціативні правила ---")
# Завантажуємо дані
data = pd.read_csv('credit_risk_dataset.csv').dropna()

# Для асоціативних правил потрібні бінарні дані (True/False)
# Візьмемо кілька категорій: тип житла (OWN/RENT) та мета кредиту (EDUCATION/MEDICAL)
cat_data = data[['person_home_ownership', 'loan_intent']]
# перетворення на бінарну матрицю
basket = pd.get_dummies(cat_data).astype(bool)

# Знаходимо часті набори з мінімальною підтримкою 10%
frequent_itemsets = apriori(basket, min_support=0.1, use_colnames=True)

# Генеруємо правила
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.5)

# Виводимо найцікавіші правила, відсортовані за підтримкою
print("Знайдені асоціативні правила (Топ-5):")
top_rules = rules.sort_values('support', ascending=False).head(5)
for idx, row in top_rules.iterrows():
    antecedents = list(row['antecedents'])[0]
    consequents = list(row['consequents'])[0]
    print(f"Якщо {antecedents} => То {consequents} (Впевненість: {row['confidence']:.2f})")