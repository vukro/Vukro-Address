"""
Utility to generate random, but realistic-looking, postal addresses.

All code lives in this single module so it can be dropped into other projects
without additional imports.  The generated addresses are composed from curated
lists of common street names, suffixes, cities, states, and postal codes.  The
script can be executed directly to print one or more random addresses.
"""
from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from typing import Iterable, Iterator, List, Sequence


# Sample data pulled from common U.S. street names and cities.  The lists are
# intentionally short to keep the file compact; add more entries as needed to
# increase variety.
STREET_NAMES: Sequence[str] = (
    "Oak",
    "Maple",
    "Pine",
    "Cedar",
    "Elm",
    "Washington",
    "Lake",
    "Hill",
    "View",
    "Walnut",
    "Sunset",
    "River",
    "Cherry",
    "Broad",
    "High",
    "Jackson",
    "Franklin",
    "Lincoln",
    "Spruce",
    "Sycamore",
)

STREET_SUFFIXES: Sequence[str] = (
    "St",
    "Ave",
    "Blvd",
    "Rd",
    "Dr",
    "Ln",
    "Pl",
    "Ct",
    "Way",
    "Terrace",
)

CITY_NAMES: Sequence[str] = (
    "Springfield",
    "Riverton",
    "Fairview",
    "Georgetown",
    "Clinton",
    "Centerville",
    "Greenville",
    "Madison",
    "Newport",
    "Oak Grove",
    "Kingston",
    "Lexington",
    "Milford",
    "Franklin",
    "Union",
    "Winchester",
)

STATE_CODES: Sequence[str] = (
    "AL",
    "AK",
    "AZ",
    "AR",
    "CA",
    "CO",
    "CT",
    "DE",
    "FL",
    "GA",
    "HI",
    "ID",
    "IL",
    "IN",
    "IA",
    "KS",
    "KY",
    "LA",
    "ME",
    "MD",
    "MA",
    "MI",
    "MN",
    "MS",
    "MO",
    "MT",
    "NE",
    "NV",
    "NH",
    "NJ",
    "NM",
    "NY",
    "NC",
    "ND",
    "OH",
    "OK",
    "OR",
    "PA",
    "RI",
    "SC",
    "SD",
    "TN",
    "TX",
    "UT",
    "VT",
    "VA",
    "WA",
    "WV",
    "WI",
    "WY",
)

ZIP_CODES: Sequence[str] = (
    "30301",
    "60601",
    "70112",
    "73301",
    "80201",
    "85001",
    "94102",
    "10001",
    "19103",
    "33101",
    "48201",
    "53703",
    "63101",
    "44101",
    "55401",
    "90001",
    "64101",
    "02108",
    "15222",
    "97201",
)


@dataclass(frozen=True)
class Address:
    """Container for the components of a postal address."""

    street_number: int
    street_name: str
    street_suffix: str
    city: str
    state: str
    postal_code: str

    def __str__(self) -> str:  # pragma: no cover - trivial formatting
        return (
            f"{self.street_number} {self.street_name} {self.street_suffix}, "
            f"{self.city}, {self.state} {self.postal_code}"
        )


def _choice(seq: Sequence[str]) -> str:
    """Return a random element from *seq*.

    The helper wraps :func:`random.choice` so the selection logic can be swapped
    out easily (e.g., to support cryptographic randomness) without touching
    every call site.
    """

    if not seq:
        raise ValueError("Cannot choose from an empty sequence")
    return random.choice(seq)


def generate_address() -> Address:
    """Generate a single random :class:`Address`."""

    street_number = random.randint(1, 9999)
    street_name = _choice(STREET_NAMES)
    street_suffix = _choice(STREET_SUFFIXES)
    city = _choice(CITY_NAMES)
    state = _choice(STATE_CODES)
    postal_code = _choice(ZIP_CODES)
    return Address(street_number, street_name, street_suffix, city, state, postal_code)


def generate_addresses(count: int) -> Iterator[Address]:
    """Yield *count* random addresses."""

    for _ in range(count):
        yield generate_address()


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""

    parser = argparse.ArgumentParser(description="Generate random postal addresses")
    parser.add_argument(
        "count",
        type=int,
        nargs="?",
        default=1,
        help="Number of addresses to generate (default: 1)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Seed for the pseudo-random number generator",
    )
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> List[str]:
    """Entry point for command line usage.

    Returns the generated addresses as strings to make unit testing easier.
    """

    args = parse_args(argv)
    if args.count < 1:
        raise SystemExit("count must be at least 1")

    if args.seed is not None:
        random.seed(args.seed)

    addresses = [str(address) for address in generate_addresses(args.count)]
    for address in addresses:
        print(address)
    return addresses


if __name__ == "__main__":
    main()
