import pytest

from src.exceptions import InvalidStatusTransitionError, OrderNotFoundError, OutOfStockError
from src.models import DeviceStatus
from src.services import InventoryService, OrderService


def test_full_repair_lifecycle_and_loyalty_discount(db_session):
    inventory = InventoryService(db_session)
    orders = OrderService(db_session)

    inventory.register_or_restock_part(
        sku="BAT-IP13", name="Battery iPhone 13", price=80.0, quantity=5
    )

    order1 = orders.create_order(
        client_name="Alisha",
        client_phone="+11231231234",
        device_type="smartphone",
        brand="Apple",
        problem_description="drains quickly",
        initial_labor_cost=40.0,
    )

    orders.add_part_to_order(order_id=order1.id, part_sku="BAT-IP13", quantity=1)
    assert order1.device.status == DeviceStatus.IN_PROGRESS

    orders.complete_order(order_id=order1.id)
    assert order1.calculate_total_cost() == 120.0
    assert inventory.get_part_by_sku("BAT-IP13").stock_quantity == 4

    order2 = orders.create_order(
        client_name="Jason",
        client_phone="+1341414887",
        device_type="laptop",
        brand="Lenovo",
        problem_description="dust removal",
        initial_labor_cost=100.0,
    )
    orders.complete_order(order_id=order2.id)

    assert order2.client.id == order1.client.id
    assert order2.client.discount_percent == 5.0
    assert order2.calculate_total_cost() == 95.0


def test_add_part_out_of_stock_does_not_corrupt_order(db_session):
    inventory = InventoryService(db_session)
    orders = OrderService(db_session)

    inventory.register_or_restock_part(
        sku="SCR-SAM-S23", name="Display Samsung S23", price=200.0, quantity=1
    )

    order = orders.create_order(
        client_name="Mary",
        client_phone="+14131247891",
        device_type="smartphone",
        brand="Samsung",
        problem_description="crack",
    )

    with pytest.raises(OutOfStockError):
        orders.add_part_to_order(order_id=order.id, part_sku="SCR-SAM-S23", quantity=3)

    assert inventory.get_part_by_sku("SCR-SAM-S23").stock_quantity == 1
    assert len(order.order_parts) == 0


def test_complete_nonexistent_order_raises_error(db_session):
    orders = OrderService(db_session)
    with pytest.raises(OrderNotFoundError):
        orders.complete_order(order_id=123)

def test_mark_order_ready_and_filter_by_status(db_session):
    orders = OrderService(db_session)

    order = orders.create_order(
        client_name="Max",
        client_phone="+15208324",
        device_type="laptop",
        brand="HP",
        problem_description="wont turn on",
        initial_labor_cost=60.0,
    )

    ready_order = orders.mark_order_ready(order.id)
    assert ready_order.device.status == DeviceStatus.READY

    ready_list = orders.list_orders(status=DeviceStatus.READY)
    assert len(ready_list) == 1
    assert ready_list[0].id == order.id


def test_invalid_status_transitions_on_completed_order(db_session):
    orders = OrderService(db_session)
    order = orders.create_order(
        client_name="Max Artemis",
        client_phone="+37529123123123",
        device_type="tablet",
        brand="Apple",
        problem_description="screen replacement",
        initial_labor_cost=90.0,
    )

    orders.complete_order(order.id)

    with pytest.raises(InvalidStatusTransitionError):
        orders.complete_order(order.id)

    with pytest.raises(InvalidStatusTransitionError):
        orders.mark_order_ready(order.id)