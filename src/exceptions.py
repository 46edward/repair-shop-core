class RepairShopError(Exception):
    """Base exception for all errors"""

    pass


class InvalidCostError(RepairShopError, ValueError):
    pass


class OutOfStockError(RepairShopError):
    """Error when attempt to deduct more parts than are available in stock"""

    pass


class EntityNotFoundError(RepairShopError):
    """Base error"""


class OrderNotFoundError(EntityNotFoundError):
    """Order not found by ID"""

    pass


class ClientNotFoundError(EntityNotFoundError):
    """Client fot found"""

    pass


class PartNotFoundError(EntityNotFoundError):
    """Part not found by ID"""

    pass

class InvalidStatusTransitionError(RepairShopError):
    """Status is invalid for order"""

    pass