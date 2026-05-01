import pytest
from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax


class TestSimpleInterest:
    def test_calculation_1(self):
        assert calculate_simple_interest(1000, 5, 2) == 100.0

    def test_calculation_2(self):
        assert calculate_simple_interest(5000, 10, 3) == 1500.0

    def test_zero_values(self):
        assert calculate_simple_interest(1000, 5, 0) == 0.0
        assert calculate_simple_interest(0, 5, 2) == 0.0
        assert calculate_simple_interest(1000, 0, 2) == 0.0

    def test_negative_values(self):
        with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
            calculate_simple_interest(-1000, 5, 2)
        with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
            calculate_simple_interest(1000, -5, 2)
        with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
            calculate_simple_interest(1000, 5, -2)


class TestCompoundInterest:
    def test_calculation_1(self):
        result = calculate_compound_interest(1000, 5, 2, n=1)
        assert abs(result - 1102.5) < 0.01

    def test_calculation_2(self):
        result = calculate_compound_interest(5000, 10, 3, n=4)
        assert abs(result - 6724.44) < 0.01

    def test_zero_values(self):
        assert calculate_compound_interest(1000, 5, 0) == 1000.0
        assert calculate_compound_interest(0, 5, 2) == 0.0

    def test_negative_values(self):
        with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
            calculate_compound_interest(-1000, 5, 2)
        with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
            calculate_compound_interest(1000, -5, 2)
        with pytest.raises(ValueError, match="Аргументы должны быть неотрицательными"):
            calculate_compound_interest(1000, 5, -2)

    def test_invalid_n(self):
        with pytest.raises(ValueError, match="n должно быть целым положительным числом"):
            calculate_compound_interest(1000, 5, 2, n=0)
        with pytest.raises(ValueError, match="n должно быть целым положительным числом"):
            calculate_compound_interest(1000, 5, 2, n=-1)
        with pytest.raises(ValueError, match="n должно быть целым положительным числом"):
            calculate_compound_interest(1000, 5, 2, n=1.5)


class TestTax:
    def test_calculation_1(self):
        assert calculate_tax(1000, 13) == 130.0

    def test_calculation_2(self):
        assert calculate_tax(50000, 20) == 10000.0

    def test_zero_values(self):
        assert calculate_tax(1000, 0) == 0.0
        assert calculate_tax(0, 13) == 0.0

    def test_invalid_tax_rate(self):
        with pytest.raises(ValueError, match="tax_rate должен быть между 0 и 100"):
            calculate_tax(1000, -5)
        with pytest.raises(ValueError, match="tax_rate должен быть между 0 и 100"):
            calculate_tax(1000, 101)
