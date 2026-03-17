def calcula(billamt,tippercent):
    total=billamt*(1+0.01*tippercent)
    total=round(total,2)
    print("please pay $ or CAD ",total)
calcula(100,200000000)

#activity 2

def minecraft(a):
    return(a*a*a)
def mace(a):
    if a %3==0:
        return minecraft(a)
    else:
        return False
print(mace(9))
print(mace(4))
    

#activity 3

def factorial(a):
    """this is the recursive function of finding the factorial"""
    if a==0 or a==1:
        return 1
    else:
        return a*factorial(a-1)
print(factorial.__doc__)
print("factorial of 0 is",factorial(0))
print("factorial of 1 is",factorial(1))
print("factorial of 2 is",factorial(2))
print("factorial of 3 is",factorial(3))
print("factorial of 4 is",factorial(4))
print("factorial of 5 is",factorial(5))






    
    