
# input: Two natural numbers B and C — the results of Bob's and Charlie's die rolls.
def answer(B,C):
    compareTo = 0
    if B > compareTo:
        compareTo = B

    if C > compareTo:
        compareTo = C

    numerator = 7 - compareTo
    denominator = 6

    if numerator == denominator:
        numerator= 1; denominator = 1
    elif numerator % 3 == 0 and denominator % 3 == 0:
        numerator //= 3 ; denominator //= 3
    elif numerator % 2 == 0 and denominator % 2 == 0:
        numerator //= 2 ; denominator //= 2

   



    # output: A string with the probability of Alice winning in the form of an 
    # irreducible fraction in format A/B, where A — the numerator, and B — the 
    # denominator.
    return str(numerator) + "/" + str(denominator)

print(answer(1, 1)) 
print(answer(2, 4))
print(answer(3, 5))  
print(answer(6, 6))  
print(answer(2, 2))  
print(answer(3, 2))  
