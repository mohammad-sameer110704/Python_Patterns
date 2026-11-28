# 1 2 3 4 5 
# 1 2 3 4 
# 1 2 3 
# 1 2 
# 1 
def pattern6(n):
    if n < 1 :
            return print("Invalid Input ,Enter a number greater than 0 ")
    for i in range(n):
        for j in range(1,n+1-i):
            print(j,end=" ")
        print("")
n = int(input("Enter a number greater than 0 : "))
pattern6(n)
