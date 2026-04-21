📌 Blog API (Django REST Framework)

REST API для управления постами и комментариями с аутентификацией и системой прав доступа.

🚀 Возможности
Аутентификация пользователей (JWT / Token)
Создание, просмотр, редактирование и удаление постов
Добавление и просмотр комментариев
Пагинация списка постов
Ограничение доступа:
Только автор может изменять или удалять свои посты и комментарии
Неавторизованные пользователи могут только просматривать опубликованные посты
🛠️ Стек технологий
Python 3.x
Django
Django REST Framework
SQLite (по умолчанию)
JWT / Token Authentication
Swagger / ReDoc
📂 Структура проекта
POST_API/
│── post/          # приложение для постов
│── user/          # пользователи
│── POST_API/      # основной конфиг проекта
│── manage.py
│── requirements.txt
⚙️ Установка и запуск
1. Клонирование проекта
git clone https://github.com/your-username/post_api.git
cd post_api
2. Виртуальное окружение
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows
3. Установка зависимостей
pip install -r requirements.txt
4. Применение миграций
python manage.py migrate
5. Создание суперпользователя
python manage.py createsuperuser
6. Запуск сервера
python manage.py runserver
🔐 Аутентификация

Используется JWT / Token Authentication.

Получение токена:
POST /api/token/
Использование токена:
Authorization: Bearer <your_token>
📡 API эндпоинты
📝 Посты
GET /api/v1/posts/ — список постов (с пагинацией)
POST /api/v1/posts/ — создать пост (только авторизованные)
GET /api/v1/posts/{id}/ — получить пост
PUT /api/v1/posts/{id}/ — обновить пост (только автор)
DELETE /api/v1/posts/{id}/ — удалить пост (только автор)
💬 Комментарии
GET /api/v1/posts/{id}/comments/ — список комментариев
POST /api/v1/posts/{id}/comments/ — добавить комментарий
🔒 Права доступа
Гости:
могут только просматривать опубликованные посты
Авторизованные пользователи:
могут создавать посты и комментарии
Автор контента:
может редактировать и удалять только свои данные
📄 Документация API

После запуска доступна по адресам:

Swagger:
http://127.0.0.1:8000/swagger/
ReDoc:
http://127.0.0.1:8000/redoc/
🧪 Тесты

Не реализованы (по заданию)

⭐ Дополнительно
Использование PostgreSQL (опционально)
Возможность расширения функционала (лайки, поиск, фильтрация)
👨‍💻 Автор
Zhoomart Dootkulov

