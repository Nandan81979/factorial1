# test_factorial.py

import pytest
from factorial import factorial

def test_factorial_of_zero():
    assert factorial(0) == 1

def test_factorial_of_positive_number():
    assert factorial(5) == 120

def test_factorial_of_one():
    assert factorial(1) == 1

def test_factorial_raises_on_negative():
    with pytest.raises(ValueError):
        factorial(-3)
