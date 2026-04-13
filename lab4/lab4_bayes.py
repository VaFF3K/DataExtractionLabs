from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, recall_score, precision_score

print("--- Етап 5: Байєсівська класифікація текстів ---")

# Створюємо невеликий набір текстових даних (пости на форумі)
texts = [
    # Технічні тексти
    "Купив нову відеокарту NVIDIA, ігри тепер літають",
    "Як правильно налаштувати Python для розробки",
    "Мій процесор Intel сильно гріється під час рендеру",
    "Допоможіть виправити помилку в коді на React",
    "Збірка комп'ютера: яку материнську плату обрати?",
    "Як встановити драйвери на комп'ютер та відеокарту",
    "Материнська плата не бачить оперативну пам'ять",
    # Спортивні тексти
    "Сьогодні був чудовий футбольний матч, наша команда перемогла",
    "Які правила рокіровки в шахах?",
    "Хто виграв останній турнір з тенісу?",
    "Спортивна аналітика: шанси на перемогу в чемпіонаті",
    "Новий світовий рекорд у легкій атлетиці",
    "Тренування перед марафоном: поради бігунам",
    "Баскетбольний клуб підписав нового гравця"
]
# Мітки класів
labels = ["Tech", "Tech", "Tech", "Tech", "Tech", "Tech", "Tech", 
          "Sport", "Sport", "Sport", "Sport", "Sport", "Sport", "Sport"]

# Перетворюємо текст у числові вектори (матриця частот слів)
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

# Тренувальна і тестова вибірки
X_train, X_test, y_train, y_test = train_test_split(X, labels, test_size=0.3, random_state=42)

# Навчаємо Наївний Байєсівський класифікатор
model = MultinomialNB()
model.fit(X_train, y_train)

# Прогнозуємо та оцінюємо
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
recall = recall_score(y_test, y_pred, pos_label="Tech", zero_division=0)
precision = precision_score(y_test, y_pred, pos_label="Tech", zero_division=0)

print(f"Точність (Accuracy): {accuracy:.2f}")
print(f"Чутливість (Recall для 'Tech'): {recall:.2f}")
print(f"Точність передбачення (Precision для 'Tech'): {precision:.2f}")

# Тестуємо на новому реченні
test_text = ["Які загальні правила гри в шахи?"]
test_vec = vectorizer.transform(test_text)
print(f"\nПрогноз для '{test_text[0]}': Клас '{model.predict(test_vec)[0]}'")