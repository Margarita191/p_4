import math


def a_n(n):
    """n-й член послідовності: n^3 / (n + 1) * e^(-n)."""
    return n ** 3 / (n + 1) * math.exp(-n)


def sum_series(e):
    """Додає члени, поки виконується умова |a_n| >= e."""
    n = 1
    s = 0
    while abs(a_n(n)) >= e:     
        s += a_n(n)           
        n += 1                  
    return s, n - 1             # сума й кількість доданих членів


e = float(input("Введіть точність e (наприклад, 0.0001): "))
s, count = sum_series(e)
print(f"Сума членів послідовності до точності {e}: {s:.6f}")
print("Кількість доданих членів:", count)
