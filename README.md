# Repair Shop Core

Чистое ядро системы управления сервисным центром на Python 3.13 и SQLAlchemy 2.0. Оно независимо без привязки к слою UI для того чтобы к нему можно было подключать любые внешние клиенты Телеграм-бота, web интнерфейс или desktop интерфейсы. 

## Архитектура моего проекта

Проект разделён на:

* `src/models/`
* `src/repositories/` — слой доступа к БД
* `src/services/`
* `src/exceptions.py`
* `src/database.py`
* `alembic/` — миграции схемы базы данных.
* `tests/` — unit и интеграционные тесты на pytest

## Основные сущности проекта
```ClientModel``` - клиенты. Поиск и регистрация по номеру телефона. Накопительная программа лояльности (Повышение скидки до 5% после двух завершенных заказов и до 10% после 5 завершенных заказов). 

```DeviceModel``` - девайсы. Цикл ремонта из DeviceStatus: ACCEPTED -> IN_PROGRES -> READY -> COMPLETED с проверкой от не последовательной смены статуса.

```PartModel``` - склад запчастей. Запчасти имеюь уникальный номер артикула sku. Контролируются остатки запчастей.

```RepairOrderModel```, ```OrderPartModel``` - заказы. Добавление устройства в заказы. Списание запчастей со склада. Рассчет итоговой стоимости работ с учетом скидки клиента.

## Подключение интерфейса к ядру

```create_order(client_name, client_phone, device_type, brand, problem_description)``` - поиск существующего или регистриаця нового клиента и создание/привязка нового заказа

```add_part_to_order(order_id, part_sku, quantity)``` - списание запчастей со склада для заказа и перевод статуса заказа в IN_PROGRESS

```mark_order_ready(order_id)``` - перевод заказа в статус READY (готов к выдаче).

```get_order(order_id)``` ```list_orders()``` ```get_order_summary(order_id)``` - получение данных по заказам.

```register_or_restock_part(sku, name, price, quantity)``` - регистрация новой запчасти или пополнение остатков существующей

```get_part_by_sku(sku)``` ```get_low_stock_alerts()``` ```list_parts``` - получение данных по запчастям.


## Стек моего проекта

* **Язык:** Python v3.13
* **ORM и миграции:** SQLAlchemy 2.0, Alembic
* **Тестирование:** pytest
* **Контроль качества кода:** ruff, mypy
* **CI:** GitHub Actions

## Локальная установка и запуск проекта

1. Установка зависимостей

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Конфигурация

```
cp .env.example .env
python -m alembic upgrade head
```

3. Тест и проверка

```
python -m pytest -v
ruff check .
mypy src
```