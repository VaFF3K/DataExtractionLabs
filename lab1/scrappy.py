import requests 
from bs4 import BeautifulSoup 
import csv 

# GET-запит для отримання вмісту сайту 
url = 'https://www.example.com'
response = requests.get(url, verify=False)

# Аналіз HTML-вмісту за допомогою Beautiful Soup 
soup = BeautifulSoup(response.content, 'html.parser') 

# Добування тегу <title> та його тексту
title = soup.find('title').get_text()
print(f"Знайдено заголовок: {title}")

# Зберігаємо отримані дані у структурований формат CSV
with open('data.csv', 'w', newline='', encoding='utf-8') as file: 
    writer = csv.writer(file)
    writer.writerow([title])

print("Дані успішно збережено у файл data.csv") 