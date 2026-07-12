# write a python program that counts factorial of multiple numbers simultaneously using multiple.pool
# data = [1000000, 2000000, 3000000, 4000000]


import multiprocessing
import os

def fact(no):
    fact = 1
    for i in range(1, no + 1):
        fact *= i
    return fact


def main():
    print("The pid of main is:", os.getpid())

    data = [10, 15, 20, 25]
    result = []

    pobj = multiprocessing.Pool()
    result = pobj.map(fact,data)
    pobj.close()
    pobj.join()
    print("The Result is:", result)

if __name__ == "__main__":
    main()