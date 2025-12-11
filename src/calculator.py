"""
Модуль калькулятора для выполнения базовых математических операций.
Используется как объект тестирования для демонстрации автоматизированного тестирования.
"""


class Calculator:
    """Класс калькулятора для выполнения математических операций."""
    
    def add(self, a: float, b: float) -> float:
        """
        Сложение двух чисел.
        
        Args:
            a: Первое число
            b: Второе число
            
        Returns:
            Сумма a и b
        """
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        """
        Вычитание двух чисел.
        
        Args:
            a: Уменьшаемое
            b: Вычитаемое
            
        Returns:
            Разность a и b
        """
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        """
        Умножение двух чисел.
        
        Args:
            a: Первый множитель
            b: Второй множитель
            
        Returns:
            Произведение a и b
        """
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        """
        Деление двух чисел.
        
        Args:
            a: Делимое
            b: Делитель
            
        Returns:
            Частное a и b
            
        Raises:
            ValueError: Если делитель равен нулю
        """
        if b == 0:
            raise ValueError("Деление на ноль невозможно")
        return a / b
    
    def power(self, a: float, b: float) -> float:
        """
        Возведение числа в степень.
        
        Args:
            a: Основание
            b: Показатель степени
            
        Returns:
            Результат возведения a в степень b
        """
        return a ** b
    
    def sqrt(self, a: float) -> float:
        """
        Вычисление квадратного корня.
        
        Args:
            a: Число для извлечения корня
            
        Returns:
            Квадратный корень из a
            
        Raises:
            ValueError: Если число отрицательное
        """
        if a < 0:
            raise ValueError("Нельзя извлечь квадратный корень из отрицательного числа")
        return a ** 0.5


