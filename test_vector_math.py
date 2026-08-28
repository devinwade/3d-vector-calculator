"""Unit tests for the vector_math module."""

import pytest
from vector_math import distance_3d


def test_distance_3d_standard() -> None:
    """verify standard 3D Pythagorean distance calculation."""
    distance = distance_3d((0.0, 0.0, 0.0), (1.0, 2.0, 2.0))
    assert distance == pytest.approx(3.0)


def test_distance_3d_same_point() -> None:
    """verify zero distance when start and end points are identical."""
    distance = distance_3d((5.5, -2.1, 10.0), (5.5, -2.1, 10.0))
    assert distance == pytest.approx(0.0)


def test_distance_3d_negatives() -> None:
    """verify calculations spanning negative coordinate quadrants."""
    distance = distance_3d((-2.0, -1.0, -4.0), (1.0, 3.0, 8.0))
    assert distance == pytest.approx(13.0)