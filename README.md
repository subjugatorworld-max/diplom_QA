# Diplom_QA — Автотесты для веб-интерфейса и REST API GitHub

Дипломный проект Skypro по автоматизации тестирования трёх ключевых функций [GitHub](https://github.com):

**Отчёт о тестировании в Yonote:** [Открыть дипломный отчёт](https://sebastian-p.yonote.ru/share/8bcd6035-f86c-484f-9de3-3da36cffc606)

1. **Управление репозиториями (CRUD):** создание, чтение метаданных, обновление описания, удаление, проверка дубликата и доступа без токена.
2. **Управление задачами (Issues):** создание задачи через API с проверкой отображения в веб-интерфейсе и негативная проверка без обязательного поля `title`.
3. **Поиск по репозиториям и задачам:** поиск публичных репозиториев и открытых Issues через REST API, а также поиск и пустая выдача в веб-интерфейсе.

## Стек

- Python, `pytest`, `requests`, `selenium`, `python-dotenv`, `faker`
- Интеграция с Test IT: `testit-adapter-pytest`
- Отчётность: `allure-pytest` и Allure CLI
- Браузер: Google Chrome (драйвер подбирается автоматически через Selenium Manager)

## Структура проекта

```text
Diplom_QA/
├── .env                    # Локальные секреты (не попадает в Git)
├── .gitignore
├── connection_config.ini   # Конфиг подключения к Test IT (не попадает в Git)
├── pytest.ini              # Настройки pytest и маркеры
├── conftest.py             # Фикстуры api_client, github_username, temp_repo, driver
├── api/
│   ├── __init__.py
│   └── github_client.py    # Клиент для GitHub REST API (2022-11-28)
├── pages/
│   ├── __init__.py
│   ├── repo_page.py        # Page Object страницы репозитория и вкладки Issues
│   └── search_page.py      # Page Object страницы поиска
└── tests/
    ├── __init__.py
    ├── test_repos_api.py   # API-тесты репозиториев и Issues (TC-01, TC-02, TC-06, TC-10, TC-11)
    ├── test_github_e2e.py  # Сквозные тесты API -> UI (TC-03, TC-04)
    └── test_search.py      # Тесты поиска по API и UI (TC-07, TC-08, TC-09, TC-13)
```

В UI-тестах не используется `time.sleep` — синхронизация реализована через явные ожидания `WebDriverWait`. Временный публичный репозиторий для E2E-проверок создаётся один раз на сессию (`scope="session"`) и удаляется после завершения прогона.

## Подготовка к запуску

### 1. Клонирование и виртуальное окружение

git clone [https://github.com/subjugatorworld-max/diplom_QA]
cd Diplom_QA
python -m venv .venv

Активация на Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

Активация на macOS / Linux:

```bash
source .venv/bin/activate
```

### 2. Установка зависимостей

```bash
python -m pip install pytest selenium requests python-dotenv faker testit-adapter-pytest allure-pytest
```

### 3. Переменные окружения (`.env`)

Выпустите на GitHub **Personal Access Token (classic)** с правами `repo` и `delete_repo`, затем создайте файл `.env` в корне проекта:

```env
GITHUB_TOKEN=ghp_ваш_токен_github
GITHUB_USERNAME=ваш_логин_github
TMS_PRIVATE_TOKEN=ваш_приватный_токен_testit
```

### 4. Подключение к Test IT (опционально)

Для выгрузки прогона в Test IT создайте в корне `connection_config.ini`:

```ini
[testit]
url = https://ваше_пространство.testit.software
projectId = uuid_проекта
configurationId = uuid_конфигурации
testRunId = uuid_запущенного_прогона_из_тест_плана
adapterMode = 1
certValidation = true
```

## Запуск тестов

Запуск всех 11 тестов:

```bash
python -m pytest -v
```

Запуск по маркерам (`smoke`, `api`, `ui`, `e2e`) или по имени теста:

```bash
python -m pytest -m api -v
python -m pytest -m ui -v
python -m pytest -k test_search_repositories_ui -v
```

> При частых подряд запусках GitHub может временно вернуть `403` (secondary rate limit) на создание репозиториев. В таком случае достаточно подождать 10–15 минут перед повторным прогоном, но если уже пришло предупреждение о частых запусках, то придется ждать 60 минут.

## Формирование отчётов

### Allure

Сбор результатов и открытие HTML-отчёта (требуется установленный Allure CLI и Java):

```bash
python -m pytest --alluredir=allure-results --clean-alluredir -v
allure serve allure-results
```

### Test IT + Allure за один прогон

Перед запуском в PowerShell убедитесь, что задана переменная `TMS_PRIVATE_TOKEN`:

```powershell
\$env:TMS_PRIVATE_TOKEN="ваш_приватный_токен_testit"
python -m pytest --alluredir=allure-results --testit -v
```

## Безопасность

Файлы `.env` и `connection_config.ini`, а также папки `.venv/`, `allure-results/` и `allure-report/` добавлены в `.gitignore` и не должны попадать в репозиторий.
