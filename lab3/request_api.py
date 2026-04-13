import requests
import csv
from datetime import datetime

# 1. Налаштування API
API_KEY = '4A797234DBD6C3A46B2561C6286DE60F'
APP_ID = '1643320'

# endpoint API для отримання новин гри
url = "http://api.steampowered.com/ISteamNews/GetNewsForApp/v0002/"

# Параметри запиту
params = {
    'appid': APP_ID,
    'count': 100, # останні 100 публікацій
    'maxlength': 0, # отримання повного тексту
    'format': 'json',
    'key': API_KEY
}

print("Збираємо новини розробників з бази Steam...")

try:
    # Запит
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        news_items = data['appnews']['newsitems']
        
        filtered_patches = []
        
        # Фільтр "лише патчі"
        for item in news_items:
            # лише офіційні пости розробників у Steam
            if item['feedname'] == 'steam_community_announcements':
                title = item['title'].lower()
            # пошук ключових слів в заголовку та перевірка наявності цифр версії (напр. "1.")
                if 'update' in title or 'patch' in title or 'release notes' in title or 'hotfix' in title:
                
                # перетворення Unix-часу на звичний формат дати
                # API Steam віддає час у секундах, напр. 1711234567
                    real_date = datetime.fromtimestamp(item['date']).strftime('%Y-%m-%d %H:%M')
                
                # Збереження фільтрованих даних
                    filtered_patches.append([
                        real_date,
                        item['title'],
                        item['url']
                ])
                
        print(f"З 100 останніх постів знайдено {len(filtered_patches)} реальних оновлень/патчів.")
        
        # Збереження у файл
        filename = 'stalker2_major_updates.csv'
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Дата виходу', ' Назва оновлення', ' Посилання на Steam'])
            writer.writerows(filtered_patches)
            
        print(f"Дані успішно експортовано у файл '{filename}'")
        
    else:
        print(f"Помилка сервера. Код статусу: {response.status_code}")

except Exception as e:
    print(f"Сталася помилка: {e}")