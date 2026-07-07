#Check Tutorial tab to know how to to solve.

#The included code stub will read an integer, , from STDIN.

#Without using any string methods, try to print the following:

#123...N

#Note that "..." represents the consecutive values in between.

###Example

#N = 5

#Print String 12345

#Input Format

#The first line contains an integer n

#Constraints

#Output Format

#Print the list of integers from 1 through n as a string, without spaces.

def nToString (n):
    i = 1

    strN = ""

    for i in range(i, n+1, 1):
        strN += str(i)
    
    result = print(strN)

    return result
    
n = int(input())    
nToString(n)