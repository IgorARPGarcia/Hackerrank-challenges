#Given the names and grades for each student in a class of students, store them in a nested list and print the name(s) of any student(s) having the second lowest grade.

#Note: If there are multiple students with the second lowest grade, order their names alphabetically and print each name on a new line.

#Example

#The ordered list of scores is , so the second lowest score is . There are two students with that score: . Ordered alphabetically, the names are printed as:

#alpha
#beta

#Input Format

#The first line contains an integer, , the number of students.
#The subsequent lines describe each student over lines.
#- The first line contains a student's name.
#- The second line contains their grade.

#Constraints

#    There will always be one or more students having the second lowest grade.

#Output Format

#Print the name(s) of any student(s) having the second lowest grade in. If there are multiple students, order their names alphabetically and print each one on a new line.

#Sample Input 0

#5
#Harry
#37.21
#Berry
#37.21
#Tina
#37.2
#Akriti
#41
#Harsh
#39

#Sample Output 0

#Berry
#Harry

def studentsOrder(arrStudents):
    arr = []
    auxV = 0
    auxVStr = ""
    scoreArr = []
    namesArr = []
    secondLowest = 0
    secondLowestName = ""
    namesOrder = []

    for i in range(0, len(arrStudents), 1):
        #arr.append(arrStudents[i] + arrStudents[i + 1])
        if(i % 2 != 0):
            arr.append(float(arrStudents[i]))
            scoreArr.append(float(arrStudents[i]))
        else:
            arr.append(arrStudents[i])
            namesArr.append(arrStudents[i])
    
    for i in range(0, len(scoreArr) -  1, 1):
        for j in range(0, len(scoreArr) - 1, 1):
            if(scoreArr[j] > scoreArr[j + 1]):
                auxV = scoreArr[j]
                scoreArr[j] = scoreArr[j + 1]
                scoreArr[j + 1] = auxV

    for i in range(0, len(namesArr) -1, 1):
        for j in range(0, len(namesArr) -1, 1):
            if(namesArr[j] > namesArr[j + 1]):
                auxVStr = namesArr[j]
                namesArr[j] = namesArr[j + 1]
                namesArr[j + 1] = auxVStr

    for i in range(0, len(scoreArr) - 1, 1):
        if(scoreArr[i + 1] == scoreArr[i]):
            continue
        elif(scoreArr[i + 1] > scoreArr[i]):
            secondLowest = scoreArr[i + 1]
            break
        elif(scoreArr[i] == scoreArr[-1] and scoreArr[i] > scoreArr[i - 1]):
            secondLowest = scoreArr[i - 1]
        else:
            continue

    for i in range(0, len(arr) - 1, 1):
        if(arr[i] == secondLowest):
            secondLowestName = arr[i - 1]
            namesOrder.append(secondLowestName)
            
    for i in range(0, len(namesOrder) - 1, 1):
        for j in range(0, len(namesOrder) - 1, 1):
            if(namesOrder[j] > namesOrder[j + 1]):
                auxVStr = namesOrder[j]
                namesOrder[j] = namesOrder[j + 1]
                namesOrder[j + 1] = auxVStr

    print(f"arr: {arr}")
    print(f"scoreArr: {scoreArr}")
    print(f"namesArr: {namesArr}")
    print(f"namesOrder: {namesOrder}")

    for i in namesOrder:
        print(i)

    return None

n = int(input())
arrStudents = []

for i in range(0, n*2, 1):
    arrStudents.append(input())

print(arrStudents)
studentsOrder(arrStudents)