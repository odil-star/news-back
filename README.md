# News Project — Django Backend

REST API бэкенд новостного сайта на Django + DRF.

## Стек

- Python 3.10+
- Django 5.0
- Django REST Framework 3.15
- SQLite (встроена, настройка не требуется)
- django-cors-headers
- Pillow (для загрузки изображений)

## Быстрый старт

### 1. Создать виртуальное окружение

```bash
python -m venv venv
```

### 2. Активировать окружение

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Установить зависимости

```bash
pip install -r requirements.txt
```

### 4. Применить миграции

```bash
python manage.py migrate
```

### 5. Загрузить тестовые данные (опционально)

```bash
python manage.py loaddata news_app/fixtures/initial_data.json
```

### 6. Создать суперпользователя (для админ-панели)

```bash
python manage.py createsuperuser
```

### 7. Запустить сервер

```bash
python manage.py runserver
```

Сервер запустится на `http://127.0.0.1:8000/`

---

## API Endpoints

| Метод | URL | Описание |
|-------|-----|----------|
| GET | `/api/news/` | Список всех новостей |
| POST | `/api/news/` | Создать новость |
| GET | `/api/news/<id>/` | Получить новость по ID |
| PUT | `/api/news/<id>/` | Обновить новость |
| PATCH | `/api/news/<id>/` | Частично обновить новость |
| DELETE | `/api/news/<id>/` | Удалить новость |
| GET | `/api/categories/` | Список категорий |
| POST | `/api/categories/` | Создать категорию |

## Примеры запросов

### Получить список новостей
```bash
curl http://127.0.0.1:8000/api/news/
```

### Создать категорию
```bash
curl -X POST http://127.0.0.1:8000/api/categories/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Наука", "slug": "nauka"}'
```

### Создать новость
```bash
curl -X POST http://127.0.0.1:8000/api/news/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Заголовок", "content": "Текст новости", "category": 1}'
```

### Создать новость с изображением
```bash
curl -X POST http://127.0.0.1:8000/api/news/ \
  -F "title=Заголовок" \
  -F "content=Текст новости" \
  -F "category=1" \
  -F "image=@/path/to/image.jpg"
```

## Структура проекта

```
news_project/          # Конфигурация Django
├── settings.py        # Настройки (БД, MEDIA, CORS, DRF)
├── urls.py            # Корневые URL
├── wsgi.py
└── asgi.py

news_app/              # Приложение новостей
├── models.py          # Модели Category и News
├── serializers.py     # DRF сериализаторы
├── views.py           # Generic views (ListCreate, RetrieveUpdateDestroy)
├── urls.py            # URL приложения
├── admin.py           # Регистрация моделей в админке
└── fixtures/
    └── initial_data.json  # Тестовые данные (3 категории + 3 новости)

manage.py
requirements.txt
```

## Админ-панель

После создания суперпользователя доступна по адресу: `http://127.0.0.1:8000/admin/`

Возможности:
- Управление новостями с фильтрацией по категории и дате
- Поиск по заголовку и тексту
- Управление категориями с автогенерацией slug
