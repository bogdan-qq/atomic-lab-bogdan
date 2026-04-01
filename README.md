# Практическая работа: Локальный рабочий процесс

**Студент:** Малышев Богдан  
**Репозиторий:** https://github.com/bogdan-qq/atomic-lab-bogdan

---

## Цель
Освоить атомарные коммиты, воспроизводимость окружения, автоматизацию и pre-commit хуки.

---

## Выполненные этапы

### Этап 1. Нарушение атомарности
- Создан `app.py` со смешанной логикой
- Создан `requirements.txt` без версий
- Коммит `Initial setup`
- Файл `analysis.md` с анализом рисков

### Этап 2. Атомарные коммиты
Внесены 3 изменения, разделены через `git add -p`:
- `refactor: rename variables for clarity`
- `feat: add user status function`
- `fix: add error handling to auth and logging`

### Этап 3. Воспроизводимость
- Создано виртуальное окружение
- Сгенерирован `requirements.lock.txt`
- Добавлен `.gitignore`
- Проверен "чистый старт"

### Этап 4. Автоматизация
- Создан `run.ps1` (install, test, run, clean)
- Настроен pre-commit (black, flake8)
- Написаны тесты (11 тестов, структура Given-When-Then)

---

## Результаты

### 1. Атомарные коммиты
![Атомарные коммиты](screenshots/atomic-commits.png)

### 2. Тесты (11 passed)
![Тесты](screenshots/tests-passed.png)

### 3. Pre-commit hook (блокировка)
![Pre-commit](screenshots/pre-commit-fail.png)

### 4. Запуск приложения
![Запуск](screenshots/run-app.png)

### 5. Чистый старт
![Чистый старт](screenshots/clean-start.png)

### 6. Автоматизация run.ps1
![run.ps1](screenshots/run-ps1.png)

---

## Список коммитов

| Хэш | Сообщение |
|-----|-----------|
| ccb9c0f | docs: add README with screenshots |
| da67d2c | feat: add user status function |
| a5f796e | refactor: rename variables for clarity |
| 957372e | docs: add analysis |
| 987d377 | Initial setup |

---

## Ответы на вопросы

**1. Как git add -p помогает при git bisect?**  
Позволяет создавать атомарные коммиты. При bisect каждый коммит содержит одно изменение, что точно указывает на источник ошибки.

**2. Зачем нужен requirements.lock.txt?**  
Фиксирует точные версии ВСЕХ зависимостей. Обеспечивает одинаковое окружение у всех разработчиков.

**3. Преимущество Makefile перед README?**  
Makefile — исполняемая документация. Одна команда вместо ручного ввода 5-10 инструкций.

**4. Как тесты реализуют "живую документацию"?**  
Тесты с Given-When-Then показывают ожидаемое поведение и всегда актуальны. Фиксация seed (random.seed(42)) делает тесты детерминированными.

**5. Что будет при make install на чистой машине?**  
Создастся виртуальное окружение, установятся точные версии зависимостей из lock-файла. Окружение будет идентично разработческому.

---

## Вывод

Освоены: атомарные коммиты (`git add -p`), воспроизводимость (`requirements.lock.txt`), автоматизация (`run.ps1`), pre-commit хуки, тесты как документация.

**Студент:** Малышев Богдан  
**Дата:** 01.04.2026
