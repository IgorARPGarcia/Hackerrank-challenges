#Given the participants' score sheet for your University Sports Day, you are required to find the runner-up score. You are given scores. Store them in a list and find the score of the runner-up.

#Input Format

#The first line contains . The second line contains an array of integers each separated by a space.

#Constraints

#Output Format

#Print the runner-up score.

#Sample Input 0

#5
#2 3 6 6 5

#Sample Output 0

#5

#Explanation 0

#Given list is [2,3,6,6,5]. The maximum score is 6, second maximum is 5. Hence, we print 5 as the runner-up score. 

def runnerUp(n, arr):
    arrInt = [0] * n
    auxV = None

    for i in range(0, len(arr), 1):
        arrInt[i] = int(arr[int(i)])

    for i in range (0, len(arrInt), 1):
        for j in range(0, len(arrInt) - 1, 1):
            if(arrInt[j] > arrInt[j + 1]):
                auxV = arrInt[j]
                arrInt[j] = arrInt[j + 1]
                arrInt[j + 1] = auxV     

    for i in range(len(arrInt) - 1, 0, -1):
        if(arrInt[i] > arrInt[i - 1]):
            break
        else:
            continue
    
    print(arrInt)
    result = print(arrInt[i - 1])
    return result

n = int(input())
arr = input().split(" ")
print(arr)

runnerUp(n, arr)