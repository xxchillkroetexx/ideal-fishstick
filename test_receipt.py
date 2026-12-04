import pytest

audit_log = []


class Receipt:
    def __init__(self):
        self.items = []
        self.total = 0

    def add_item(self, price):
        self.items.append(price)
        self.total += price
        audit_log.append(f"added {price}")


@pytest.fixture
def receipt():
    yield Receipt()    # Setup: frische Instanz für jeden Test
    audit_log.clear()  # Teardown: Log nach jedem Test leeren


def test_starts_empty(receipt):
    assert receipt.total == 0


def test_accumulates_total_and_logs_each_addition(receipt):
    receipt.add_item(10)
    receipt.add_item(20)
    assert receipt.total == 30
    assert audit_log == ["added 10", "added 20"]
