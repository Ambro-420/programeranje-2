# fiboancijeva stevila Fn = Fn-1 + Fn-2, vsako fibonacijevo stevilo je vsota prejšnjih dveh
#rekurzvna verzija
def fib(n):
    """funcija izračuna n-to fibonaccijevo stevlo """
    if n <= 1:
        return n
    else:
        return fib(n-1) + fib(n-2)

#for n in range(100):
#    print("F("+ str(n) + ") =  " + str(fib(n)))
#    print("F({:d}) = {:10,d}".format(n, fib(n)))
#    print(f"F{n:d} = {fib(n):,d}")  #

# iterativna verzija funcije fib
def fib2(n):
    """iterativna verzija"""
    nums = [0,1]
    for _ in range(2,n+2):
        nums.append(nums[-1] + nums[-2])
    return nums[-1]

for n in range(100):
#    print("F("+ str(n) + ") =  " + str(fib(n)))
#    print("F({:d}) = {:10,d}".format(n, fib(n)))
    print(f"F{n:d} = {fib2(n):,d}")  #