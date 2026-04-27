import pytest

from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax

def test_simple_interest_int_numbers_success():
    result = calculate_simple_interest(
        principal=100,
        rate=100,
        time=100
    )
    assert isinstance(result, float)
    assert result == 10000.0


def test_simple_interest_time_success():
    result = calculate_simple_interest(
        principal=2.5,
        rate=94.7,
        time=25
    )
    assert isinstance(result, float)
    assert result == 59.1875


def test_simple_interest_time_zero():
    result = calculate_simple_interest(
        principal=0,
        rate=94.7,
        time=25
    )
    assert isinstance(result, float)
    assert result == 0.0


def test_simple_interest_time_negative():
    with pytest.raises(ValueError) as result:
        calculate_simple_interest(
            principal=20,
            rate=-5,
            time=25
        )
    assert str(result.value) == "Аргументы должны быть неотрицательными"


def test_compound_interest_without_n_success():
    result = calculate_compound_interest(
        principal=2,
        rate=2,
        time=3
    )
    assert isinstance(result, float)
    assert result == 2.1224160000000003


def test_compound_interest_success():
    result = calculate_compound_interest(
        principal=7,
        rate=5.6,
        time=3,
        n=4
    )
    assert isinstance(result, float)
    assert result == 8.270913902426853


def test_compound_interest_zero():
    result = calculate_compound_interest(
        principal=0,
        rate=5.6,
        time=0,
        n=4
    )
    assert isinstance(result, float)
    assert result == 0.0


def test_compound_interest_negative_n():
    with pytest.raises(ValueError) as result:
        calculate_compound_interest(
            principal=7,
            rate=5.6,
            time=0,
            n=-4
        )
    assert str(result.value) == "n должно быть целым положительным числом"


def test_compound_interest_negative_principal():
    with pytest.raises(ValueError) as result:
        calculate_compound_interest(
            principal=-7,
            rate=5.6,
            time=0,
            n=4
        )
    assert str(result.value) == "Аргументы должны быть неотрицательными"


def test_calculate_tax_success_int_arguments():
    result = calculate_tax(
        amount=150,
        tax_rate=76
    )
    assert isinstance(result, float)
    assert result == 114.0


def test_calculate_tax_success():
    result = calculate_tax(
        amount=228.7,
        tax_rate=86.4
    )
    assert isinstance(result, float)
    assert result == 197.5968


def test_calculate_tax_zero():
    result = calculate_tax(
        amount=0,
        tax_rate=86.4
    )
    assert isinstance(result, float)
    assert result == 0.0


def test_calculate_tax_negative_amount():
    with pytest.raises(ValueError) as result:
        calculate_tax(
            amount=-150,
            tax_rate=76)
    assert str(result.value) == "Аргументы должны быть неотрицательными"

def test_calculate_tax_negative_tax_rate():
    with pytest.raises(ValueError) as result:
        calculate_tax(
            amount=150,
            tax_rate=-76.2)
    assert str(result.value) == "tax_rate должна быть от 0 до 100"

def test_calculate_tax_success_negative_overrate_tax_rate():
    with pytest.raises(ValueError) as result:
        calculate_tax(
            amount=150,
            tax_rate=546)
    assert str(result.value) == "tax_rate должна быть от 0 до 100"
