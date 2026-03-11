import requests

from application import calculate_salary
from application.db.people import get_employees
from datetime import datetime

response = requests.get('https://api.github.com')
print(f"Статус ответа от GitHub: {response.status_code}")

if __name__ == '__main__':
    print("Запуск программы Бухгалтерия")
    print("Текущая дата и время:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    calculate_salary()
    get_employees()



