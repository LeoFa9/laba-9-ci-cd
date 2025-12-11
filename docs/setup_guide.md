# Подробный гайд по запуску проекта и деплою на GitHub

## Содержание

1. [Локальная настройка проекта](#локальная-настройка-проекта)
2. [Запуск тестов локально](#запуск-тестов-локально)
3. [Создание репозитория на GitHub](#создание-репозитория-на-github)
4. [Загрузка кода на GitHub](#загрузка-кода-на-github)
5. [Проверка работы GitHub Actions](#проверка-работы-github-actions)
6. [Решение проблем](#решение-проблем)

---

## Локальная настройка проекта

### Шаг 1: Проверка установки Python

Убедитесь, что Python установлен на вашем компьютере:

```bash
python --version
# или
python3 --version
```

Должна быть версия 3.9 или выше. Если Python не установлен:
- **Windows:** Скачайте с [python.org](https://www.python.org/downloads/)
- **macOS:** `brew install python3` или скачайте с python.org
- **Linux:** `sudo apt-get install python3 python3-pip` (Ubuntu/Debian)

### Шаг 2: Создание виртуального окружения (рекомендуется)

Виртуальное окружение изолирует зависимости проекта от других проектов.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

После активации в начале строки терминала появится `(venv)`.

### Шаг 3: Установка зависимостей

Установите все необходимые пакеты из `requirements.txt`:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Проверьте установку:
```bash
pip list
```

Должны быть установлены: pytest, pytest-cov и другие зависимости.

---

## Запуск тестов локально

### Базовый запуск тестов

```bash
pytest tests/ -v
```

Флаг `-v` (verbose) показывает подробный вывод с названиями каждого теста.

### Запуск с покрытием кода

```bash
pytest tests/ --cov=src --cov-report=term-missing
```

Это покажет:
- Какие строки кода покрыты тестами
- Какие строки не покрыты
- Процент покрытия

### Запуск конкретного теста

```bash
pytest tests/test_calculator.py::TestCalculator::test_add_positive_numbers -v
```

### Запуск всех тестов с HTML отчетом

```bash
pytest tests/ --html=report.html --self-contained-html
```

Отчет откроется в браузере.

### Ожидаемый результат

При успешном выполнении вы увидите что-то вроде:

```
========================= test session starts ==========================
platform win32 -- Python 3.11.0, pytest-7.4.3
collected 16 items

tests/test_calculator.py::TestCalculator::test_add_positive_numbers PASSED
tests/test_calculator.py::TestCalculator::test_add_negative_numbers PASSED
...
========================= 16 passed in 0.15s ==========================
```

---

## Создание репозитория на GitHub

### Шаг 1: Регистрация/Вход в GitHub

1. Перейдите на [github.com](https://github.com)
2. Войдите в свой аккаунт или создайте новый

### Шаг 2: Создание нового репозитория

1. Нажмите кнопку **"+"** в правом верхнем углу
2. Выберите **"New repository"**

3. Заполните форму:
   - **Repository name:** `laba-9-ci-cd` (или любое другое имя)
   - **Description:** "Лабораторная работа 9: Интеграция автотестов в CI/CD"
   - **Visibility:** Выберите **Public** (публичный репозиторий обязателен для задания)
   - **НЕ** добавляйте README, .gitignore или лицензию (мы уже создали их)

4. Нажмите **"Create repository"**

### Шаг 3: Копирование URL репозитория

После создания репозитория GitHub покажет страницу с инструкциями. Скопируйте URL репозитория (например, `https://github.com/ваш-username/laba-9-ci-cd.git`). Он понадобится на следующем шаге.

---

## Загрузка кода на GitHub

### Вариант 1: Через командную строку (Git)

#### Шаг 1: Инициализация Git репозитория

Откройте терминал в папке проекта и выполните:

```bash
# Проверка, что Git установлен
git --version

# Если Git не установлен:
# Windows: скачайте с git-scm.com
# macOS: xcode-select --install
# Linux: sudo apt-get install git
```

#### Шаг 2: Инициализация и первый коммит

```bash
# Инициализация репозитория
git init

# Добавление всех файлов
git add .

# Создание первого коммита
git commit -m "Initial commit: добавлен калькулятор и тесты с CI/CD"
```

#### Шаг 3: Подключение к удаленному репозиторию

```bash
# Добавление удаленного репозитория (замените URL на ваш)
git remote add origin https://github.com/ваш-username/laba-9-ci-cd.git

# Проверка подключения
git remote -v
```

#### Шаг 4: Отправка кода на GitHub

```bash
# Переименование ветки в main (если нужно)
git branch -M main

# Отправка кода
git push -u origin main
```

Если потребуется авторизация:
- **GitHub больше не поддерживает пароли** для HTTPS
- Используйте **Personal Access Token** (PAT) или **SSH ключи**

**Создание Personal Access Token:**
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token (classic)
3. Выберите scope: `repo` (полный доступ к репозиториям)
4. Скопируйте токен и используйте его как пароль при `git push`

**Или используйте SSH:**
```bash
# Генерация SSH ключа (если еще нет)
ssh-keygen -t ed25519 -C "your_email@example.com"

# Добавление ключа в GitHub: Settings → SSH and GPG keys → New SSH key
# Затем используйте SSH URL:
git remote set-url origin git@github.com:ваш-username/laba-9-ci-cd.git
```

### Вариант 2: Через GitHub Desktop

1. Скачайте [GitHub Desktop](https://desktop.github.com/)
2. Установите и войдите в аккаунт
3. File → Add Local Repository → выберите папку проекта
4. Введите commit message и нажмите "Commit to main"
5. Publish repository → выберите созданный репозиторий → Publish

### Вариант 3: Через веб-интерфейс GitHub (для небольших изменений)

1. На странице репозитория нажмите "uploading an existing file"
2. Перетащите файлы или выберите их
3. Commit changes

---

## Проверка работы GitHub Actions

### Шаг 1: Открытие вкладки Actions

1. Перейдите на страницу вашего репозитория на GitHub
2. Откройте вкладку **"Actions"** в верхнем меню

### Шаг 2: Проверка выполнения workflow

После первого push вы должны увидеть:
- Запущенный workflow "Run Automated Tests"
- Желтый кружок (в процессе выполнения) или зеленую галочку (успешно)

### Шаг 3: Просмотр деталей выполнения

1. Нажмите на название workflow
2. Нажмите на конкретный запуск (run)
3. Разверните каждый шаг, чтобы увидеть логи

**Ожидаемый результат:**
- ✅ Все шаги должны быть зелеными
- ✅ В логах шага "Run tests with pytest" должно быть: `16 passed`
- ✅ В конце должна быть зеленая галочка

### Шаг 4: Проверка артефактов

1. В конце страницы выполнения workflow найдите секцию "Artifacts"
2. Должен быть артефакт "coverage-report"
3. Его можно скачать для просмотра отчета о покрытии

### Шаг 5: Проверка badge (опционально)

На странице репозитория в README можно добавить badge статуса:

```markdown
![Tests](https://github.com/ваш-username/laba-9-ci-cd/workflows/Run%20Automated%20Tests/badge.svg)
```

---

## Тестирование workflow

### Тест 1: Проверка автоматического запуска при push

1. Внесите небольшое изменение в код (например, добавьте комментарий)
2. Сделайте commit и push:
```bash
git add .
git commit -m "Test: проверка автоматического запуска тестов"
git push
```
3. Проверьте, что workflow запустился автоматически

### Тест 2: Проверка запуска при pull request

1. Создайте новую ветку:
```bash
git checkout -b test-branch
```

2. Внесите изменение и создайте PR:
```bash
git add .
git commit -m "Test PR"
git push -u origin test-branch
```

3. На GitHub создайте Pull Request
4. Проверьте, что workflow запустился для PR

### Тест 3: Ручной запуск workflow

1. Перейдите в Actions → Run Automated Tests
2. Нажмите "Run workflow" справа
3. Выберите ветку и нажмите "Run workflow"
4. Проверьте, что workflow запустился

---

## Решение проблем

### Проблема 1: Workflow не запускается

**Симптомы:** После push workflow не появляется в Actions

**Решения:**
1. Проверьте путь к файлу: `.github/workflows/run-tests.yml` (с точкой в начале!)
2. Проверьте синтаксис YAML (используйте онлайн валидатор)
3. Убедитесь, что файл добавлен в Git: `git add .github/workflows/run-tests.yml`
4. Проверьте, что файл закоммичен: `git log --oneline` должен показывать коммит

### Проблема 2: Тесты падают в CI

**Симптомы:** Workflow запускается, но тесты не проходят

**Решения:**
1. Запустите тесты локально: `pytest tests/ -v`
2. Проверьте версии зависимостей в `requirements.txt`
3. Посмотрите логи в GitHub Actions для деталей ошибки
4. Убедитесь, что все файлы загружены (особенно `src/` и `tests/`)

### Проблема 3: Ошибка "ModuleNotFoundError"

**Симптомы:** `ModuleNotFoundError: No module named 'src'`

**Решения:**
1. Убедитесь, что структура проекта правильная:
   ```
   laba_9/
   ├── src/
   │   ├── __init__.py
   │   └── calculator.py
   ├── tests/
   │   └── test_calculator.py
   ```
2. Проверьте, что `__init__.py` есть в папке `src/`
3. В workflow можно добавить установку в режиме разработки:
   ```yaml
   - name: Install package
     run: pip install -e .
   ```

### Проблема 4: Ошибка установки зависимостей

**Симптомы:** Ошибка при `pip install -r requirements.txt`

**Решения:**
1. Проверьте, что `requirements.txt` находится в корне проекта
2. Проверьте синтаксис `requirements.txt`
3. Убедитесь, что файл добавлен в Git

### Проблема 5: Git push отклонен

**Симптомы:** `error: failed to push some refs`

**Решения:**
1. Если репозиторий не пустой на GitHub:
   ```bash
   git pull origin main --allow-unrelated-histories
   git push -u origin main
   ```
2. Проверьте права доступа к репозиторию
3. Используйте правильный метод аутентификации (PAT или SSH)

### Проблема 6: Workflow выполняется слишком долго

**Симптомы:** Workflow работает больше 5 минут

**Решения:**
1. Это нормально для первого запуска (установка зависимостей)
2. Последующие запуски должны быть быстрее благодаря кэшированию
3. Если все еще медленно, проверьте логи на узкие места

---

## Полезные команды Git

```bash
# Проверка статуса
git status

# Просмотр изменений
git diff

# Просмотр истории коммитов
git log --oneline

# Отмена изменений в файле
git checkout -- filename

# Добавление конкретного файла
git add path/to/file

# Создание новой ветки
git checkout -b branch-name

# Переключение на ветку
git checkout branch-name

# Слияние веток
git merge branch-name

# Просмотр удаленных репозиториев
git remote -v

# Обновление из удаленного репозитория
git pull origin main
```

---

## Чек-лист перед защитой

- [ ] Все файлы загружены на GitHub
- [ ] Репозиторий публичный
- [ ] GitHub Actions workflow успешно выполняется (зеленая галочка)
- [ ] Все тесты проходят (16 passed)
- [ ] Локально тесты тоже проходят
- [ ] Документация полная и актуальная
- [ ] README.md содержит описание проекта
- [ ] Структура проекта правильная

---

## Дополнительные ресурсы

- [Документация GitHub Actions](https://docs.github.com/en/actions)
- [Документация pytest](https://docs.pytest.org/)
- [Git Handbook](https://guides.github.com/introduction/git-handbook/)
- [Markdown Guide](https://www.markdownguide.org/)

---

**Успехов в выполнении лабораторной работы! 🚀**


