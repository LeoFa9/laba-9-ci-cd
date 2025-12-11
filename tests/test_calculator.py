"""
Модуль с автоматизированными тестами для класса Calculator.
Использует pytest для организации и запуска тестов.
"""

# комментарий в самом начале файла для проверки воркфлоу
# второй комментарий для нового коммита
# еще один комментарий

import pytest
from src.calculator import Calculator


class TestCalculator:
    """Класс с тестами для Calculator."""
    
    @pytest.fixture
    def calc(self):
        """Фикстура для создания экземпляра калькулятора."""
        return Calculator()
    
    def test_add_positive_numbers(self, calc):
        """Тест сложения положительных чисел."""
        assert calc.add(2, 3) == 5
        assert calc.add(10, 20) == 30
    
    def test_add_negative_numbers(self, calc):
        """Тест сложения отрицательных чисел."""
        assert calc.add(-2, -3) == -5
        assert calc.add(-10, 5) == -5
    
    def test_add_zero(self, calc):
        """Тест сложения с нулем."""
        assert calc.add(5, 0) == 5
        assert calc.add(0, 0) == 0
    
    def test_subtract_positive_numbers(self, calc):
        """Тест вычитания положительных чисел."""
        assert calc.subtract(10, 3) == 7
        assert calc.subtract(5, 5) == 0
    
    def test_subtract_negative_numbers(self, calc):
        """Тест вычитания отрицательных чисел."""
        assert calc.subtract(-5, -3) == -2
        assert calc.subtract(5, -3) == 8
    
    def test_multiply_positive_numbers(self, calc):
        """Тест умножения положительных чисел."""
        assert calc.multiply(3, 4) == 12
        assert calc.multiply(5, 0) == 0
    
    def test_multiply_negative_numbers(self, calc):
        """Тест умножения отрицательных чисел."""
        assert calc.multiply(-3, 4) == -12
        assert calc.multiply(-3, -4) == 12
    
    def test_divide_positive_numbers(self, calc):
        """Тест деления положительных чисел."""
        assert calc.divide(10, 2) == 5
        assert calc.divide(9, 3) == 3
    
    def test_divide_negative_numbers(self, calc):
        """Тест деления отрицательных чисел."""
        assert calc.divide(-10, 2) == -5
        assert calc.divide(-10, -2) == 5
    
    def test_divide_by_zero(self, calc):
        """Тест деления на ноль - должно вызывать исключение."""
        with pytest.raises(ValueError, match="Деление на ноль невозможно"):
            calc.divide(10, 0)
    
    def test_divide_float_result(self, calc):
        """Тест деления с результатом в виде дроби."""
        assert calc.divide(7, 2) == 3.5
        assert calc.divide(1, 3) == pytest.approx(0.333333, rel=1e-5)
    
    def test_power_positive_numbers(self, calc):
        """Тест возведения в степень положительных чисел."""
        assert calc.power(2, 3) == 8
        assert calc.power(5, 2) == 25
        assert calc.power(10, 0) == 1
    
    def test_power_negative_base(self, calc):
        """Тест возведения в степень отрицательного основания."""
        assert calc.power(-2, 2) == 4
        assert calc.power(-2, 3) == -8
    
    def test_sqrt_positive_number(self, calc):
        """Тест извлечения квадратного корня из положительного числа."""
        assert calc.sqrt(9) == 3
        assert calc.sqrt(16) == 4
        assert calc.sqrt(0) == 0
    
    def test_sqrt_negative_number(self, calc):
        """Тест извлечения квадратного корня из отрицательного числа - должно вызывать исключение."""
        with pytest.raises(ValueError, match="Нельзя извлечь квадратный корень из отрицательного числа"):
            calc.sqrt(-1)
    
    def test_sqrt_float_result(self, calc):
        """Тест извлечения квадратного корня с дробным результатом."""
        assert calc.sqrt(2) == pytest.approx(1.414213, rel=1e-5)
        assert calc.sqrt(5) == pytest.approx(2.236067, rel=1e-5)


