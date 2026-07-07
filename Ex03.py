#Task
#The provided code stub reads an integer, , from STDIN. For all non-negative integers , print .

#Example

#The list of non-negative integers that are less than n = 3 is [0, 1, 2]. Print the square of each number on a separate line.

def squareArray(n):
    numbersArray = []
    squareResult = []
    i = 0
    
    for i in range(i, n, 1):
        numbersArray.append(i)
    
    for i in numbersArray:
        if(i >= 0):
              squareResult.append(i**2)

    for i in squareResult:
         print(f"{i}")
    
n = int(input())    
    
squareArray(n)