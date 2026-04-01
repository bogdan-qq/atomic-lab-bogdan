import json
import os

def validate_user(data):
    """Валидация данных пользователя"""
    if not data.get('name'):
        raise ValueError("Name is required")
    if len(data.get('name', '')) < 3:
        raise ValueError("Name must be at least 3 characters")
    return True

def calculate_discount(price, user_level):
    """Бизнес-логика расчета скидки"""
    if user_level == 'gold':
        discount = 0.2
    elif user_level == 'silver':
        discount = 0.1
    else:
        discount = 0.05
    return price * (1 - discount)

def main():
    print("=== User Discount System ===")
    user_data = {'name': 'John', 'level': 'gold'}
    try:
        validate_user(user_data)
        price = 100.0
        final_price = calculate_discount(price, user_data['level'])
        print(f"Final price: ${final_price:.2f}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()