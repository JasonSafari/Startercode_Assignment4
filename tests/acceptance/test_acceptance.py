import os
import sys

import pytest

# Make the driver and package importable even if pytest is run without the
# pythonpath setting from pyproject.toml.
_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
for _p in (os.path.join(_ROOT, "src"), os.path.join(_ROOT, "drivers")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from booking_driver import BookingDriver  


@pytest.fixture
def driver():
    """A fresh application driver for every scenario."""
    return BookingDriver()


# Messages are part of the business contract the system communicates.
UNDERAGE = "Customer does not meet age requirement"
INVALID_QUANTITY = "Invalid ticket quantity"
NOT_ENOUGH_SEATS = "Not enough seats available"
SOLD_OUT = "Movie sold out"


# SUCCESS SCENARIOS
def test_successful_booking_reduces_available_seats(driver):
    """Scenario 1: Successful booking (rules 1, 2, 4)."""
    driver.given_a_movie_with_available_seats(20)
    driver.given_a_customer_aged(25)

    driver.when_the_customer_books_tickets(2)

    driver.then_the_booking_is_successful()
    driver.then_tickets_booked_are(2)
    driver.then_seats_remaining_are(18)


def test_customer_exactly_13_can_book(driver):
    """Scenario 2: Minimum age boundary (rule 1)."""
    driver.given_a_movie_with_available_seats(10)
    driver.given_a_customer_aged(13)

    driver.when_the_customer_books_tickets(1)

    driver.then_the_booking_is_successful()
    driver.then_seats_remaining_are(9)


def test_booking_all_remaining_seats_succeeds(driver):
    """Scenario 3: Booking exactly the available seats (rules 3, 4)."""
    driver.given_a_movie_with_available_seats(5)
    driver.given_a_customer_aged(30)

    driver.when_the_customer_books_tickets(5)

    driver.then_the_booking_is_successful()
    driver.then_seats_remaining_are(0)



# FAILURE SCENARIOS
def test_underage_customer_cannot_book(driver):
    """Scenario 4: Customer under 13 is rejected (rule 1)."""
    driver.given_a_movie_with_available_seats(20)
    driver.given_a_customer_aged(12)

    driver.when_the_customer_books_tickets(1)

    driver.then_the_booking_is_rejected()
    driver.then_the_rejection_reason_is(UNDERAGE)
    driver.then_seats_remaining_are(20)


def test_zero_tickets_is_rejected(driver):
    """Scenario 5: Zero tickets is an invalid quantity (rule 2)."""
    driver.given_a_movie_with_available_seats(20)
    driver.given_a_customer_aged(25)

    driver.when_the_customer_books_tickets(0)

    driver.then_the_booking_is_rejected()
    driver.then_the_rejection_reason_is(INVALID_QUANTITY)
    driver.then_seats_remaining_are(20)


def test_negative_tickets_is_rejected(driver):
    """Scenario 6: Negative quantity is an invalid quantity (rule 2)."""
    driver.given_a_movie_with_available_seats(20)
    driver.given_a_customer_aged(25)

    driver.when_the_customer_books_tickets(-3)

    driver.then_the_booking_is_rejected()
    driver.then_the_rejection_reason_is(INVALID_QUANTITY)
    driver.then_seats_remaining_are(20)


def test_booking_more_tickets_than_available_seats_is_rejected(driver):
    """Scenario 7: Not enough seats (rule 3)."""
    driver.given_a_movie_with_available_seats(3)
    driver.given_a_customer_aged(25)

    driver.when_the_customer_books_tickets(4)

    driver.then_the_booking_is_rejected()
    driver.then_the_rejection_reason_is(NOT_ENOUGH_SEATS)
    driver.then_seats_remaining_are(3)


def test_sold_out_movie_rejects_additional_bookings(driver):
    """Scenario 8: Sold-out movie accepts no more bookings (rule 5)."""
    driver.given_a_movie_with_available_seats(2)
    driver.given_a_customer_aged(25, name="First customer")
    driver.when_the_customer_books_tickets(2)
    driver.then_the_booking_is_successful()
    driver.then_seats_remaining_are(0)

    driver.given_a_customer_aged(30, name="Second customer")
    driver.when_the_customer_books_tickets(1)

    driver.then_the_booking_is_rejected()
    driver.then_the_rejection_reason_is(SOLD_OUT)
    driver.then_seats_remaining_are(0)
