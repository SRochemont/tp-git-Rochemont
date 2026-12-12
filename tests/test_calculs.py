from calculs import moyenne


def test_moyenne():
    assert moyenne([1, 2, 3]) == 2

import pytest


def test_moyenne_vide():
    with pytest.raises(ValueError):
        moyenne([])
