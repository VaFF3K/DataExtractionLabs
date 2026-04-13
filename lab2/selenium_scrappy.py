from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv
import time

# Ініціалізація браузера та веб=сторінки
driver = webdriver.Chrome()
driver.get('https://telemart.ua/ua/city-1323/ram/')

# Об'єкт очікування (10 секунд)
wait = WebDriverWait(driver, 10)

print("Очікуємо завантаження карток товарів...")

try:
    # Чекаємо, поки на сторінці з'явиться хоча б один елемент картки товару
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '.product-item')))
    
    # Пошук карток товарів на сторінці
    product_cards = driver.find_elements(By.CSS_SELECTOR, '.product-item')
    
    data_to_save = []
    
    print(f"Знайдено {len(product_cards)} товарів. Починаємо збір даних...")

    # Витягуємо інформацію про перші 15 позицій
    for card in product_cards[:15]:
        try:
            # Витягуємо назву та ціну з кожної картки
            title = card.find_element(By.CSS_SELECTOR, '.product-item__title').text
            price = card.find_element(By.CSS_SELECTOR, '.product-cost').text
            
            # Додаємо у наш список
            data_to_save.append([title, " " + price])
        except Exception as e:
            # якщо в картці чогось не вистачає (наприклад, ціни "Немає в наявності"), виконується пропуск
            continue

    # Збереження у файл формату CSV
    with open('telemart_ram_prices.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Назва моделі', ' Ціна']) # Заголовки колонок
        writer.writerows(data_to_save) # Записуємо всі зібрані дані
        
    print("Дані успішно збережено у файл 'telemart_ram_prices.csv'!")

except Exception as e:
    print(f"Сталася помилка під час пошуку елементів: {e}")

finally:
    # Обов'язково закриваємо браузер
    driver.quit()