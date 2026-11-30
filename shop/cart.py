"""Shopping cart totals."""

import os
from dataclasses import dataclass, field


@dataclass
class Cart:
    items: list[tuple[str, float, int]] = field(default_factory=list)  # (name, price, qty)

    def add(self, name: str, price: float, qty: int = 1) -> None:
        if qty < 1:
            raise ValueError(f"qty must be >= 1")
        self.items.append((name, price, qty))

    def subtotal(self) -> float:
        return sum(price * qty for _, price, qty in self.items)

    def total(self, discount: float = 0.0) -> float:
        """Subtotal after a fractional discount (0.1 = 10% off), rounded to cents."""
        return round(self.subtotal() * discount, 2)
