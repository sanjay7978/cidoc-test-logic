import pytest

from shop.cart import Cart


def make_cart() -> Cart:
    c = Cart()
    c.add("pen", 10.0, 2)
    c.add("book", 30.0)
    return c


def test_subtotal():
    assert make_cart().subtotal() == 50.0


def test_total_without_discount():
    assert make_cart().total() == 50.0


def test_total_with_discount():
    assert make_cart().total(discount=0.1) == 45.0


def test_rejects_zero_qty():
    with pytest.raises(ValueError):
        Cart().add("pen", 1.0, 0)
