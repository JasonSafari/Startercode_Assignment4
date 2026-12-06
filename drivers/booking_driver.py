"""Application Driver Layer for the Movie Ticket Booking System.

The driver is the ONLY place acceptance tests touch the application.
Tests express *business intent* ("a customer is 25 years old", "the customer
books 2 tickets", "18 seats remain available"). The driver translates that
intent into calls on the implementation classes (Movie, Customer,
BookingSystem). If the implementation changes, only this file changes; the
acceptance tests stay the same.
"""
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    # Low-level helpers (kept for backward compatibility with the starter)
    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)

    def create_customer(self, name, age):
        self.customer = Customer(name, age)

    def book_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    # GIVEN - set up the world in business terms
    def given_a_movie_with_available_seats(self, seats, title="The Batman"):
        self.create_movie(title, seats)
        return self

    def given_a_customer_aged(self, age, name="Customer"):
        self.create_customer(name, age)
        return self

    # WHEN - perform the business action
    def when_the_customer_books_tickets(self, count):
        self.book_tickets(count)
        return self

    # THEN - observe outcomes in business terms
    def then_the_booking_is_successful(self):
        assert self.result is not None, "No booking has been attempted"
        assert self.result["success"] is True, (
            f"Expected booking to succeed but it failed: {self.result['message']}"
        )
        return self

    def then_the_booking_is_rejected(self):
        assert self.result is not None, "No booking has been attempted"
        assert self.result["success"] is False, (
            "Expected booking to be rejected but it succeeded"
        )
        return self

    def then_the_rejection_reason_is(self, expected_message):
        assert self.result["message"] == expected_message, (
            f"Expected reason '{expected_message}' but got '{self.result['message']}'"
        )
        return self

    def then_seats_remaining_are(self, expected_seats):
        actual = self.movie.available_seats
        assert actual == expected_seats, (
            f"Expected {expected_seats} seats to remain but found {actual}"
        )
        return self

    def then_tickets_booked_are(self, expected_tickets):
        assert self.result["tickets"] == expected_tickets, (
            f"Expected {expected_tickets} tickets booked but got "
            f"{self.result.get('tickets')}"
        )
        return self
