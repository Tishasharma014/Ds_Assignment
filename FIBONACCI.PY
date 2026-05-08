# NAVE FIBONACCI

def fib_naive(n):
    if n<=1:
        return n
    return fib_naive(n-1) +fib_naive(n-2)


#MEMORIZED FIBONACCI
def fib_memo(n,memo=None):
    if memo is None:
        memo={}
    if n in memo:
        return memo[n]
    if n <=1:
        return n
    memo[n]=fib_memo(n-1,memo)+fib_memo(n-2,memo)
    return memo[n]
n=int(input("Enter a number:"))
print("Naive Fibonacci:",fib_naive(n))
print("Memorized Fibonacci:",fib_memo(n))

