import math


def f(x):
    """y = cos(x^2 + 4 ln x)."""
    return math.cos(x ** 2 + 4 * math.log(x))


k = int(input("Введіть кількість проміжків k = "))
a = 1                 
b = 6                
h = (b - a) / k        # крок табулювання

print("x          y")
for i in range(k + 1):         
    x = a + i * h              
    print(f"{x:<10.2f} {f(x):<10.3f}")
