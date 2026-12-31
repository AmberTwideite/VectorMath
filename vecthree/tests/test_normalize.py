from unittest.mock import patch

import pytest

from vecthree import vecthree as v3


def test_normalize_reuses_rounded_magnitude():
    vector = [10, -8, 0]
    with patch.object(v3, "magnitude", wraps=v3.magnitude) as magnitude:
        assert v3.normalize(vector) == [0.78087, -0.62469, 0.0]
        magnitude.assert_called_once_with(vector)
    assert vector == [10, -8, 0]


def test_normalize_empty_vector():
    assert v3.normalize([]) == []


def test_normalize_zero_magnitude():
    with pytest.raises(ZeroDivisionError):
        v3.normalize([0, 0, 0])
    with pytest.raises(ZeroDivisionError):
        v3.normalize([0.000001])


def test_normalize_iterator():
    # The first component is read before magnitude consumes the rest.
    assert v3.normalize(iter([3, 4])) == [0.75]
    with pytest.raises(ZeroDivisionError):
        v3.normalize(iter([3]))
