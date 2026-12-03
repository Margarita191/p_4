def next_term(a0, a1):
    """Повертає наступний член за формулою a(n+2) = (2*a(n+1) - 3*a(n))^2."""
    return (2 * a1 - 3 * a0) ** 2


a0 = 1                      
a1 = 3

print(a0)                  
print(a1)                  

for _ in range(8):          
    a2 = next_term(a0, a1)
    print(a2)
    a0 = a1                
    a1 = a2
