# DevOps Application

Веб-приложение на Flask с калькулятором и REST API, разработанное в рамках курса "Инструменты DevOps".

## Описание

Простое веб-приложение-калькулятор с REST API, включающее:
- Веб-интерфейс с калькулятором
- REST API для вычислений
- Health check endpoint
- Docker контейнеризация
- Docker Compose для оркестрации

## Возможности

- ✅ Веб-интерфейс с калькулятором
- ✅ REST API для вычислений (сложение, вычитание, умножение, деление)
- ✅ Health check endpoint для мониторинга
- ✅ Docker контейнеризация
- ✅ Docker Compose для оркестрации
- ✅ Переменные окружения через .env файлы
- ✅ Автоматический перезапуск при сбоях
- ✅ Health check встроенный в Docker

## Требования

- **Docker Desktop** (рекомендуется) или Docker и Docker Compose
- **Git** (для клонирования репозитория)

## Развертывание приложения

### Шаг 1: Получение исходного кода

#### Вариант A: Клонирование из Git репозитория
```bash
git clone <repository-url>
cd devops
```

#### Вариант B: Если код уже есть локально
```bash
cd C:\Users\danil\Music\devops
```

### Шаг 2: Подготовка файла окружения

Создайте файл `.env` на основе примера (если его нет):

**Windows (PowerShell):**
```powershell
Copy-Item env.example .env
```

**Windows (CMD):**
```bash
copy env.example .env
```

**Linux/Mac:**
```bash
cp env.example .env
```

При необходимости отредактируйте файл `.env` для изменения настроек:
- `PORT` - порт приложения (по умолчанию 5000)
- `APP_NAME` - название приложения
- `APP_VERSION` - версия приложения
- `DEBUG` - режим отладки (True/False)

### Шаг 3: Получение Docker образа

Docker образ собирается автоматически из исходного кода при первом запуске. Образы берутся из:
- **Базовый образ Python**: `python:3.11-slim` (загружается автоматически из Docker Hub)
- **Ваше приложение**: собирается из `Dockerfile` в текущей директории

### Шаг 4: Запуск приложения

#### Запуск через Docker Compose (рекомендуется)

```bash
# Запуск в фоновом режиме
docker-compose up -d

# Или с пересборкой образа
docker-compose up -d --build
```

#### Проверка статуса

```bash
# Проверка статуса контейнеров
docker-compose ps

# Просмотр логов
docker-compose logs -f
```

### Шаг 5: Проверка работы приложения

После запуска приложение будет доступно по адресу:
- **Веб-интерфейс**: http://localhost:5000
- **Health check**: http://localhost:5000/api/health
- **API Info**: http://localhost:5000/api/info

#### Проверка через браузер:
Откройте в браузере: http://localhost:5000

#### Проверка через curl:
```bash
curl http://localhost:5000/api/health
```

#### Проверка через PowerShell:
```powershell
Invoke-RestMethod -Uri http://localhost:5000/api/health
```

## Управление приложением

### Основные команды

```bash
# Запуск приложения
docker-compose up -d

# Остановка приложения
docker-compose stop

# Остановка и удаление контейнеров
docker-compose down

# Перезапуск приложения
docker-compose restart

# Просмотр логов
docker-compose logs -f

# Просмотр статуса
docker-compose ps

# Пересборка образа и перезапуск
docker-compose up -d --build
```

### Просмотр логов конкретного сервиса

```bash
docker-compose logs web
```

### Выполнение команд внутри контейнера

```bash
# Открыть интерактивную оболочку
docker-compose exec web bash

# Выполнить команду
docker-compose exec web python -c "print('Hello')"
```

## API Endpoints

### Основные endpoints:

- `GET /` - Главная страница с веб-интерфейсом калькулятора
- `GET /api/health` - Health check (проверка работоспособности)
- `GET /api/info` - Информация о приложении
- `POST /api/calculate` - Выполнение математических операций

### Пример использования API:

```bash
# Health check
curl http://localhost:5000/api/health

# Калькулятор (сложение)
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"a": 10, "b": 5, "operation": "add"}'
```

### Доступные операции:
- `add` - Сложение
- `subtract` - Вычитание
- `multiply` - Умножение
- `divide` - Деление

## Структура проекта

```
.
├── app.py                 # Flask приложение
├── requirements.txt       # Python зависимости
├── Dockerfile            # Docker образ
├── docker-compose.yml    # Docker Compose конфигурация
├── .env                  # Переменные окружения (создается из env.example)
├── env.example           # Пример файла .env
├── templates/            # HTML шаблоны
│   └── index.html        # Главная страница
└── README.md            # Этот файл
```

## Переменные окружения

Основные переменные (настраиваются в `.env`):

| Переменная | Описание | Значение по умолчанию |
|------------|----------|----------------------|
| `APP_NAME` | Название приложения | `DevOps Application` |
| `APP_VERSION` | Версия приложения | `1.0.0` |
| `DEBUG` | Режим отладки | `False` |
| `PORT` | Порт приложения | `5000` |
| `HOST` | Хост приложения | `0.0.0.0` |
| `FLASK_APP` | Файл приложения | `app.py` |
| `FLASK_ENV` | Окружение Flask | `production` |

## Устранение проблем

### Порт 5000 уже занят

Если порт 5000 занят другим приложением:

1. Измените порт в файле `.env`:
   ```
   PORT=5001
   ```

2. Или измените маппинг портов в `docker-compose.yml`:
   ```yaml
   ports:
     - "5001:5000"
   ```

3. Перезапустите контейнеры:
   ```bash
   docker-compose down
   docker-compose up -d
   ```

4. Откройте приложение на новом порту: http://localhost:5001

### Docker Desktop не запущен

Убедитесь, что Docker Desktop запущен:
- Проверьте иконку Docker в системном трее
- Запустите Docker Desktop вручную

### Контейнер не запускается

1. Проверьте логи:
   ```bash
   docker-compose logs web
   ```

2. Проверьте, что файл `.env` существует и корректно заполнен

3. Пересоберите образ:
   ```bash
   docker-compose down
   docker-compose build --no-cache
   docker-compose up -d
   ```

### Ошибка при сборке образа

1. Очистите старые образы:
   ```bash
   docker-compose down --rmi all
   ```

2. Пересоберите образ:
   ```bash
   docker-compose build --no-cache
   docker-compose up -d
   ```

## Дополнительная информация

### Что делает docker-compose?

Docker Compose автоматически:
- Собирает Docker образ из `Dockerfile`
- Создает и запускает контейнер с именем `devops-app`
- Пробрасывает порты для доступа к приложению
- Загружает переменные окружения из `.env`
- Монтирует директорию `templates` для обновления без пересборки
- Настраивает автоматический перезапуск при сбоях
- Выполняет health check каждые 30 секунд

Подробнее: см. `DOCKER_COMPOSE_EXPLAINED.md`

### Health Check

Приложение автоматически проверяет свое состояние через endpoint `/api/health`:
- Проверка выполняется каждые 30 секунд
- Таймаут: 10 секунд
- Количество повторов: 3
- Период запуска: 40 секунд (время на старт приложения)

### Автоматический перезапуск

Контейнер настроен на автоматический перезапуск при сбоях (`restart: unless-stopped`):
- Приложение перезапустится автоматически при ошибке
- Исключение: если контейнер остановлен вручную

## Лицензия

Учебный проект.

## Контакты

Для вопросов и предложений создайте issue в репозитории проекта.

