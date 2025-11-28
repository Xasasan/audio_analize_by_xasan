# tayyor funksiya bn factorial 
import math
result = math.factorial(5)


print(result)

# loop bn factorial
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result



# probibility of theory

# to find a combination we use this formula

#    C(n, k) = n! / (k! * (n - k)!)


omega = { 1, 2, 3, 4, 5, 6 }
# 1 / 6
