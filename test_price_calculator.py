# test_price_calculator.py
from types import SimpleNamespace
from price_calculator import PriceCalculator


def test_applies_the_rate_returned_by_the_tax_rate_provider():
    tax_rate_provider = SimpleNamespace(get_rate=lambda tax_rate_type: 0.15)
    calculator = PriceCalculator(tax_rate_provider)

    assert calculator.calculate_price(100, 3) == 115

def test_returns_base_price_unchanged_when_the_provider_returns_a_zero_rate():
    tax_rate_provider = SimpleNamespace(get_rate=lambda tax_rate_type: 0)
    calculator = PriceCalculator(tax_rate_provider)

    assert calculator.calculate_price(100, 3) == 100

def test_returns_base_price_unchanged_for_unknown_tax_rate_type():
    tax_rate_provider = SimpleNamespace(get_rate=lambda tax_rate_type: 0)
    calculator = PriceCalculator(tax_rate_provider)

    base_price = 100
    tax_rate_type = 67

    result = calculator.calculate_price(base_price, tax_rate_type)

    assert result == 100
