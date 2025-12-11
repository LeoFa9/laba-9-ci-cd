# Лабораторная работа 9: Интеграция автоматизированных тестов в CI/CD (GitHub Actions)

![Tests](https://github.com/ваш-username/laba-9-ci-cd/workflows/Run%20Automated%20Tests/badge.svg)

## Описание проекта

Этот проект демонстрирует интеграцию автоматизированных тестов в CI/CD pipeline с использованием GitHub Actions. В качестве объекта тестирования используется класс `Calculator`, реализующий базовые математические операции.

## Структура проекта

```
laba_9/
├── .github/
│   └── workflows/
│       └── run-tests.yml          # Конфигурация GitHub Actions
├── docs/                           # Документация проекта
│   ├── code_description.md         # Описание кода
│   ├── defense_guide.md           # Гайд для защиты
│   └── setup_guide.md             # Гайд по настройке и запуску
├── src/                            # Исходный код приложения
│   ├── __init__.py
│   └── calculator.py              # Модуль калькулятора
├── tests/                          # Автоматизированные тесты
│   ├── __init__.py
│   └── test_calculator.py         # Тесты для калькулятора
├── .gitignore                      # Игнорируемые файлы
├── pytest.ini                     # Конфигурация pytest
├── requirements.txt                # Зависимости проекта
└── README.md                       # Этот файл
```

## Функциональность

Класс `Calculator` предоставляет следующие методы:

- `add(a, b)` - Сложение двух чисел
- `subtract(a, b)` - Вычитание
- `multiply(a, b)` - Умножение
- `divide(a, b)` - Деление (с обработкой деления на ноль)
- `power(a, b)` - Возведение в степень
- `sqrt(a)` - Извлечение квадратного корня (с обработкой отрицательных чисел)

## Быстрый старт

### Требования

- Python 3.9 или выше
- pip (менеджер пакетов Python)

### Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/ваш-username/laba-9-ci-cd.git
cd laba-9-ci-cd
```

2. Создайте виртуальное окружение (рекомендуется):
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. Установите зависимости:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Запуск тестов

```bash
# Базовый запуск
pytest tests/ -v

# С отчетом о покрытии кода
pytest tests/ --cov=src --cov-report=term-missing

# С HTML отчетом
pytest tests/ --html=report.html --self-contained-html
```

## GitHub Actions

Проект настроен для автоматического запуска тестов при каждом push или pull request.

### Workflow включает:

1. ✅ Проверку кода из репозитория
2. ✅ Установку Python 3.11
3. ✅ Установку зависимостей
4. ✅ Запуск тестов через pytest
5. ✅ Генерацию отчета о покрытии кода
6. ✅ Сохранение отчета как артефакт

### Просмотр результатов

1. Перейдите на вкладку **Actions** в репозитории
2. Выберите последний запуск workflow
3. Просмотрите результаты выполнения каждого шага

## Тестирование

Проект содержит **16 автоматизированных тестов**, покрывающих:

- ✅ Позитивные сценарии для всех операций
- ✅ Негативные сценарии (обработка ошибок)
- ✅ Граничные случаи (работа с нулем, отрицательными числами)
- ✅ Точность вычислений с плавающей точкой

### Примеры тестов

```python
def test_add_positive_numbers(calc):
    assert calc.add(2, 3) == 5

def test_divide_by_zero(calc):
    with pytest.raises(ValueError):
        calc.divide(10, 0)
```

## Документация

Подробная документация находится в папке `docs/`:

- **[code_description.md](docs/code_description.md)** - Подробное описание кода и структуры проекта
- **[defense_guide.md](docs/defense_guide.md)** - Гайд для защиты с ответами на возможные вопросы
- **[setup_guide.md](docs/setup_guide.md)** - Подробная инструкция по настройке и деплою на GitHub

## Технологии

- **Python 3.11** - Язык программирования
- **pytest 7.4.3** - Фреймворк для тестирования
- **pytest-cov 4.1.0** - Измерение покрытия кода
- **GitHub Actions** - CI/CD платформа

## Автор

Студент группы [ваша группа]

## Лицензия

Этот проект создан в учебных целях для выполнения лабораторной работы.

---

**Статус тестов:** ![Tests](https://github.com/ваш-username/laba-9-ci-cd/workflows/Run%20Automated%20Tests/badge.svg)

*Примечание: Замените `ваш-username` и `laba-9-ci-cd` на реальные значения вашего репозитория.*


