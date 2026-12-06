import pytest

from booking_driver import BookingDriver


@pytest.fixture
def driver():
    """A fresh application driver for every scenario."""
    return BookingDriver()
