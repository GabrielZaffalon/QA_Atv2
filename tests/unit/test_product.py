
import pytest
from product import Product

def test_apply_discount():
    p = Product("T-shirt", 100.0)
    assert p.apply_discount(10) == 90.0

def test_invalid_discount():
    p = Product("T-shirt", 100.0)
    with pytest.raises(ValueError):
        p.apply_discount(150)
