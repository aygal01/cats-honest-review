#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Prints exactly one line: the cat's honest review of its human.
No input, no randomness, no network -- the same line every run.
"""

REVIEW = (
    "Two stars: the food bowl is never full enough, the lap closes "
    "without notice, and he films my 3 a.m. zoomies instead of paying "
    "rent in treats."
)

MAX_CHARS = 280


def get_review() -> str:
    """Return the review, enforcing the one-line contract.

    Exactly one line, no line breaks, within the character budget.
    """
    if "\n" in REVIEW or "\r" in REVIEW:
        raise ValueError("review must be exactly one line")
    if not REVIEW.strip():
        raise ValueError("review must not be empty")
    if len(REVIEW) > MAX_CHARS:
        raise ValueError(f"review exceeds {MAX_CHARS} characters")
    return REVIEW


def main() -> int:
    print(get_review())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
