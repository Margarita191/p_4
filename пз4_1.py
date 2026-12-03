def sum_kk(n):
    """Повертає суму k^k для k від 1 до n."""
    s = 0                       
    for k in range(1, n + 1):   
        s += k ** k             
    return s


n = int(input("n = "))
print("Сума =", sum_kk(n))
