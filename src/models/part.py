from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from src.database import Base
from src.exceptions import OutOfStockError


class PartModel(Base):
    __tablename__ = "parts"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    sku: Mapped[str] = mapped_column(
        String(50), unique=True, index=True
    )  # the parts article number is unique
    name: Mapped[str] = mapped_column(String(100))
    price: Mapped[float] = mapped_column(Float)
    stock_quantity: Mapped[int] = mapped_column(Integer, default=0)

    def deduct_stock(self, quantity) -> None:
        """Deducts parts from inventory and checks the remaining balance"""
        if quantity <= 0:
            raise ValueError("The number of parts to be writen off must be greater then zero.")
        if self.stock_quantity < quantity:
            raise OutOfStockError(
                f"Not enough {self.name} (art. {self.sku}): "
                f"Requested {quantity}, in stock {self.stock_quantity}"
            )
        self.stock_quantity -= quantity

    def restock(self, quantity):
        """Replanish the stock with new parts"""
        if quantity <= 0:
            raise ValueError("The number of items to be added must be greater than zero")
        self.stock_quantity += quantity
