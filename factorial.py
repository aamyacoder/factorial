def factorial(n):#factorial using recursion
    if n==1:
        return n
    else:
        return n*factorial(n-1)#eg 5! can be written as 5*4! which is n*(n-1)!
number=int(input("Enter a number: "))
if number<0:
    print("Factorial is not defined for negative numbers.")
elif number==0:
    print("The factorial of 0 is 1.")
else:
    print("the factorial is",factorial(number))