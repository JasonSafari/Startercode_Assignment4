"""Command-line entry point for the Movie Ticket Booking System."""
import argparse

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def run_demo():
    """Run a short demo that exercises every business rule."""
    system = BookingSystem()
    movie = Movie("The Batman", 5)
    scenarios = [
        ("Valid booking (2 tickets)", Customer("John", 25), 2),
        ("Underage customer (age 10)", Customer("Tim", 10), 1),
        ("Zero tickets", Customer("Ann", 30), 0),
        ("More tickets than seats", Customer("Bob", 40), 10),
        ("Book remaining seats (3)", Customer("Eve", 22), 3),
        ("Booking on sold-out movie", Customer("Sam", 28), 1),
    ]
    print(f"Movie Booking System v{__version__}")
    print(f"Movie: {movie.title} | Seats available: {movie.available_seats}")
    print("-" * 56)
    for label, customer, qty in scenarios:
        result = system.book_ticket(customer, movie, qty)
        status = "OK  " if result["success"] else "FAIL"
        print(f"[{status}] {label}: {result['message']} "
              f"(seats left: {movie.available_seats})")


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="movie-booking",
        description="Movie Ticket Booking System",
    )
    parser.add_argument("--version", action="version",
                        version=f"%(prog)s {__version__}")
    parser.parse_args(argv)
    run_demo()


if __name__ == "__main__":
    main()