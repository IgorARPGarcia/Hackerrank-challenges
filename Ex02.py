#Task
#The provided code stub reads two integers, and , from STDIN.

#Add logic to print two lines. The first line should contain the result of integer division, // . The second line should contain the result of float division, / .

#No rounding or formatting is necessary.

def div(n1, n2):
    intDiv = n1//n2
    
    floatDiv = n1/n2
    
    results = print(f"{intDiv}\n{floatDiv}")
    
    return results
    
n1 = int(input())
n2 = int(input())

div(n1, n2)