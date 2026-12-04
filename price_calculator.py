# price_calculator.py
class PriceCalculator:
    def __init__(self, tax_rate_provider):
        self.tax_rate_provider = tax_rate_provider

    def calculate_price(self, base_price, tax_rate_type):
        rate = self.tax_rate_provider.get_rate(tax_rate_type)
        return base_price + base_price * rate
