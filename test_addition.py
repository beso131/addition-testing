from addition import addition

def test_positive_numbers():
    assert addition(2, 3) == 5

def test_negative_numbers():
    assert addition(-2, -3) == -5

def test_zero():
    assert addition(0, 5) == 5

def test_mixed_numbers():
    assert addition(-2, 5) == 3

def test_decimal_numbers():
    assert addition(1.5, 2.5) == 4.0