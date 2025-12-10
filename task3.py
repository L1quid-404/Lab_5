# .bachynskyi_3
import json

filename = "group_data.json"

try:
    # Відкриваємо файл для читання
    with open(filename, "r", encoding="utf-8") as f:
        loaded_data = json.load(f)
    
    print("Дані прочитані з файлу:")
    
    # Виводимо дані красиво
    for surname, info in loaded_data.items():
        name, patronymic, year = info
        print(f"Прізвище: {surname}, Ім'я: {name}, По батькові: {patronymic}, Рік: {year}")

except FileNotFoundError:
    print(f"Файл {filename} не знайдено. Спочатку запустіть task2.py")
except Exception as e:
    print(f"Виникла помилка: {e}")