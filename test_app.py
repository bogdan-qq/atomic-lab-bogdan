import pytest
from app import validate_user, calculate_discount, get_user_status


class TestValidateUser:
    """Тесты валидации пользователя"""

    def test_valid_user(self):
        # GIVEN: корректные данные пользователя
        user_data = {"name": "John Doe"}

        # WHEN: вызываем валидацию
        result = validate_user(user_data)

        # THEN: возвращается True
        assert result is True

    def test_missing_name(self):
        # GIVEN: данные без имени
        user_data = {}

        # WHEN: вызываем валидацию
        # THEN: возникает ValueError
        with pytest.raises(ValueError, match="Name is required"):
            validate_user(user_data)

    def test_name_too_short(self):
        # GIVEN: имя короче 3 символов
        user_data = {"name": "Jo"}

        # WHEN: вызываем валидацию
        # THEN: возникает ValueError
        with pytest.raises(ValueError, match="at least 3 characters"):
            validate_user(user_data)


class TestCalculateDiscount:
    """Тесты расчета скидки"""

    @pytest.mark.parametrize(
        "price,level,expected",
        [
            (100, "gold", 80.0),
            (100, "silver", 90.0),
            (100, "bronze", 95.0),
        ],
    )
    def test_discount_calculation(self, price, level, expected):
        # GIVEN: цена и уровень пользователя
        # WHEN: рассчитываем скидку
        result = calculate_discount(price, level)

        # THEN: результат соответствует ожидаемому
        assert result == expected

    def test_invalid_price(self):
        # GIVEN: некорректная цена
        # WHEN: вызываем функцию
        # THEN: возникает ValueError
        with pytest.raises(ValueError, match="Price must be numeric"):
            calculate_discount("not a number", "gold")


class TestGetUserStatus:
    """Тесты определения статуса пользователя"""

    @pytest.mark.parametrize(
        "logins,days,expected",
        [
            (150, 400, "veteran"),
            (75, 200, "active"),
            (20, 50, "regular"),
            (5, 10, "new"),
        ],
    )
    def test_user_status(self, logins, days, expected):
        # GIVEN: количество логинов и дней активности
        # WHEN: определяем статус
        result = get_user_status(logins, days)

        # THEN: статус соответствует ожидаемому
        assert result == expected
