# Магазин обуви — Информационная система

## Установка

```
pip install -r requirements.txt
```

## Запуск

```
python main.py
```

При первом запуске база данных создаётся автоматически из `database.sql`.

Если нужно пересоздать базу — удалите файл `shoe_store.db` и запустите заново.

## Учётные записи

| Роль | Логин | Пароль |
|------|-------|--------|
| Администратор | 94d5ous@gmail.com | uzWC67 |
| Менеджер | 1diph5e@tutanota.com | 8ntwUp |
| Клиент | 5d4zbu@tutanota.com | rwVDh9 |

Также можно войти как Гость (без авторизации).

## Структура проекта

```
shoe-store-app/
├── main.py          — точка входа
├── database.py      — работа с БД
├── database.sql     — скрипт создания БД
├── setup_db.py      — инициализация при первом запуске
├── .flake8          — конфигурация линтера
├── requirements.txt — зависимости (Pillow, flake8)
├── er_diagram.pdf   — ER-диаграмма БД
├── flowchart.pdf    — блок-схема алгоритма (ГОСТ 19.701-90)
├── views/
│   ├── login.py         — экран авторизации
│   ├── products.py      — список товаров
│   ├── product_form.py  — форма добавления/редактирования товара
│   └── orders.py        — заказы (список + форма)
├── assets/
│   ├── products/    — фотографии товаров (1.jpg — 10.jpg)
│   ├── picture.png  — заглушка (нет фото)
│   ├── logo.png     — логотип
│   └── icon.ico     — иконка приложения
└── import/          — исходные файлы для импорта данных
```

## Линтер

```
flake8 main.py database.py setup_db.py views/
```
