def calculate_simple_interest(principal, rate, time) -> float:
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Аргументы должны быть неотрицательными")

    return float(principal * rate * time / 100)


def calculate_compound_interest(principal, rate, time, n=1) -> float:
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n должно быть целым положительным числом")
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Аргументы должны быть неотрицательными")
    return float(principal * (1 + rate / (100 * n)) ** (n * time))


def calculate_tax(amount, tax_rate) -> float:
    if amount < 0:
        raise ValueError("Аргументы должны быть неотрицательными")
    if tax_rate > 100 or tax_rate < 0:
        raise ValueError("tax_rate должна быть от 0 до 100")

    return float(amount * tax_rate / 100)
