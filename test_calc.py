"""Test pytest per il modulo calc."""

import pytest

from calc import somma


@pytest.mark.parametrize(
    ("a", "b", "atteso"),
    [
        (2, 3, 5),
        (-2, -3, -5),
        (-2, 3, 1),
        (2, -3, -1),
        (0, 0, 0),
        (0, 7, 7),
        (7, 0, 7),
        (5, -5, 0),
    ],
)
def test_somma_interi(a, b, atteso):
    assert somma(a, b) == atteso


@pytest.mark.parametrize(
    ("a", "b", "atteso"),
    [
        (0.1, 0.2, 0.3),
        (-1.5, -2.25, -3.75),
        (2.5, -1.25, 1.25),
        (0.0, 1.1, 1.1),
    ],
)
def test_somma_decimali(a, b, atteso):
    assert somma(a, b) == pytest.approx(atteso)
