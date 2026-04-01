import json
import os
import logging  # Новый импорт

# --- Изменение 1: Переименование переменных (рефакторинг) ---
def validate_user(user_data):  # было: data
    """Валидация данных пользователя"""
    if not user_data.get('name'):  # было: data
        raise ValueError("Name is required")
    if len(user_data.get('name', '')) < 3:  # было: data
        raise ValueError("Name must be at least 3 characters")
    return True

# --- Изменение 2: Новая функция (фича) ---
def get_user_status(login_count, days_active):
    """Определяет статус пользователя на основе активности"""
    if login_count > 100 and days_active > 365:
        return "veteran"
    elif login_count > 50 and days_active > 180:
        return "active"
    elif login_count > 10:
        return "regular"
    else:
        return "new"

# --- Изменение 3: Обработка ошибок (фикс) ---
def calculate_discount(price, user_level):
    """Бизнес-логика расчета скидки"""
    try:
        price = float(price)  # Добавлена обработка типов
    except (TypeError, ValueError):
        raise ValueError("Price must be numeric")
    
    if user_level == 'gold':
        discount = 0.2
    elif user_level == 'silver':
        discount = 0.1
    else:
        discount = 0.05
    return price * (1 - discount)

def main():
    # Настройка логирования (новое)
    logging.basicConfig(level=logging.INFO)
    logging.info("System started")
    
    print("=== User Discount System ===")
    user_data = {'name': 'John', 'level': 'gold'}
    try:
        validate_user(user_data)
        price = 100.0
        final_price = calculate_discount(price, user_data['level'])
        print(f"Final price: ${final_price:.2f}")
        
        # Демонстрация новой функции
        status = get_user_status(login_count=60, days_active=200)
        print(f"User status: {status}")
        
    except Exception as e:
        logging.error(f"Error occurred: {e}")
        print(f"Error: {e}")

if __name__ == "__main__":
    main()