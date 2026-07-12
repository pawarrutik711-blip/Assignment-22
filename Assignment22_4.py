# write a python program that counts how many odd numbers exist between 1 and n using pool.map()
# data = [1000000, 2000000, 3000000, 4000000]


import multiprocessing
import os

def countodd(no):
    count = 0
    for i in range(1, no + 1, 2):
        count += 1
    return count


def main():
    print("The pid of main is:", os.getpid())

    data = [1000000, 2000000, 3000000, 4000000]
    result = []

    pobj = multiprocessing.Pool()
    result = pobj.map(countodd,data)
    pobj.close()
    pobj.join()
    print("The Result is:", result)

if __name__ == "__main__":
    main()