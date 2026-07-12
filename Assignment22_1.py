# write a python program using multiprocessing.pool to calculate the sum of all even numbers from 1 to n for every number from the given list 
# data = [1000000, 2000000, 3000000, 4000000]
import multiprocessing
import os



def evensum(no):
    sum = 0
    for i in range(2, no, 2):
        sum = sum + i

    return sum


def main():
    print("The Pid of main is:", os.getpid())
    data = [1000000, 2000000, 3000000, 4000000]
    result = []

    pobj = multiprocessing.Pool()
    result = pobj.map(evensum, data)
    pobj.close()
    pobj.join()
    print("result is:", result)


if __name__ == "__main__":
    main()
