# Repair Shop Core

A clean core for a repair shop system in Python 3.13 and SQLAlchemy 2.0. It does not depend on any UI, so you can connect different clients to it: a Telegram bot, a web interface, or a desktop app.

## Project architecture

The project is split into parts:

* `src/models/` - database models
* `src/repositories/` — database access layer
* `src/services/` - business logic and services
* `src/exceptions.py` - custom errors
* `src/database.py` - database setup and session
* `alembic/` — database migrations
* `tests/` — unit and integration tests with pytest

## Main entities
```ClientModel``` - clients. Finds or creates a client by phone number. Has a loyalty discount: 5% after 2 finished orders and 10% after 5 finished orders.

```DeviceModel``` - devices. Repair flow with DeviceStatus: ACCEPTED -> IN_PROGRES -> READY -> COMPLETED

```PartModel``` - spare parts stock. Each part has a unique sku. The system tracks how many parts are left.

```RepairOrderModel```, ```OrderPartModel``` - orders. Links a device to an order, takes parts from stock, and calculates the final price with the client discount.

## Connecting UI to the core

```create_order(client_name, client_phone, device_type, brand, problem_description)``` - finds an existing client or creates a new one, and creates a new order.

```add_part_to_order(order_id, part_sku, quantity)``` - takes parts from stock for the order and sets the status to IN_PROGRESS

```mark_order_ready(order_id)``` - sets the order status to READY (ready for pickup).

```get_order(order_id)``` ```list_orders()``` ```get_order_summary(order_id)``` - gets order data.

```register_or_restock_part(sku, name, price, quantity)``` - adds new part or adds more to existing part.

```get_part_by_sku(sku)``` ```get_low_stock_alerts()``` ```list_parts``` - get more data on spare parts.


## Stack

* **Language:** Python v3.13
* **ORM and migrations:** SQLAlchemy 2.0, Alembic
* **Testing:** pytest
* **Code checks:** ruff, mypy
* **CI:** GitHub Actions

## Local Setup and Run

1. Install dependencies

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. Configuration and migrations

```
cp .env.example .env
python -m alembic upgrade head
```

3. Tests

```
python -m pytest -v
ruff check .
mypy src
```