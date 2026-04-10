import math
def is_prime(x):
    if x < 2:
        return False
    for divisor in range(2,x//2+1):
        if x%divisor == 0:
            return False
    return True
   
print(is_prime(7))