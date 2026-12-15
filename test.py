import pytest

from main import print_hi

def test_hi():
    assert print_hi('test') == 'Hi, test'