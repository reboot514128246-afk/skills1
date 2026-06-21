import pytest
from easing import linear, ease_in_quad, interpolate

def test_linear_easing():
    assert linear(0.0) == 0.0
    assert linear(0.5) == 0.5
    assert linear(1.0) == 1.0

def test_ease_in_quad():
    assert ease_in_quad(0.0) == 0.0
    assert ease_in_quad(0.5) == 0.25
    assert ease_in_quad(1.0) == 1.0

def test_interpolate():
    assert interpolate(10, 20, 0.5, easing="linear") == 15.0
    # EASING_FUNCTIONS mapping uses "ease_in" for ease_in_quad
    assert interpolate(10, 20, 0.5, easing="ease_in") == 12.5
