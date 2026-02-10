# Write a function named primes_galore that accepts a list L of non-negative integers as argument and returns the number of primes that are located at prime indices in L.
# For example:
# L = [1, 3, 11, 18, 17, 23, 6, 8, 10]
# The prime indices in the list are 2,3,5,72,3,5,7. Of these, there are prime numbers at the indices 22 and 55. Therefore, the function should return the value 22 in this case.
def is_prime(x):
    if x <= 1:
        return False
    for d in range(2, int(x ** 0.5) + 1):
        if x % d == 0:
            return False
    return True

def primes_galore(L):
    count = 0
    for i in range(len(L)):
        if is_prime(i) and is_prime(L[i]):
            count += 1
    return count
