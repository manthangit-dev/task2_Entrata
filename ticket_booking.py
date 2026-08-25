"""Simple circular-route ticket fare calculator."""

from __future__ import annotations

import sys
from typing import Sequence


ROUTE: tuple[str, ...] = ("A", "B", "C", "D", "E")
# Fare for each clockwise leg: A->B, B->C, ..., E->A.
LEG_FARES_INR: tuple[int, ...] = (10, 15, 20, 25, 30)


class InvalidInputError(ValueError):
    """Raised when a stop is not on the route."""


def normalize_stop(stop: str) -> str:
    """Trim surrounding whitespace and compare stop names case-insensitively."""
    return stop.strip().casefold()


def _stop_indexes() -> dict[str, int]:
    return {normalize_stop(stop): index for index, stop in enumerate(ROUTE)}


def calculate_fare(source: str, destination: str) -> int:
    """Calculate the clockwise fare, including circular route wrap-around."""
    indexes = _stop_indexes()
    normalized_source = normalize_stop(source)
    normalized_destination = normalize_stop(destination)

    if normalized_source not in indexes or normalized_destination not in indexes:
        raise InvalidInputError("INVALID INPUT")
    if normalized_source == normalized_destination:
        raise ValueError("INVALID OUTPUT")

    source_index = indexes[normalized_source]
    destination_index = indexes[normalized_destination]
    stop_count = len(ROUTE)
    legs = (destination_index - source_index) % stop_count

    fare = 0
    for offset in range(legs):
        fare += LEG_FARES_INR[(source_index + offset) % stop_count]
    return fare


def format_route() -> str:
    """Return the route in the direction used for fare calculation."""
    return " -> ".join((*ROUTE, ROUTE[0]))


def process_trip(source: str, destination: str) -> str:
    """Return the user-facing result for one trip."""
    try:
        fare = calculate_fare(source, destination)
    except InvalidInputError:
        return "INVALID INPUT"
    except ValueError:
        return "INVALID OUTPUT"
    return f"Fare: INR {fare}"


def main(arguments: Sequence[str] | None = None) -> None:
    """Run the command-line interface."""
    arguments = tuple(sys.argv[1:] if arguments is None else arguments)
    print(f"Available route: {format_route()}")

    if len(arguments) == 2:
        source, destination = arguments
    else:
        if arguments:
            print("Usage: python ticket_booking.py [source destination]")
            return
        source = input("Enter source stop: ")
        destination = input("Enter destination stop: ")

    print(process_trip(source, destination))


if __name__ == "__main__":
    main()
