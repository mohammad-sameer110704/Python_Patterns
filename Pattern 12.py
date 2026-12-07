# 1        1
# 12      21
# 123    321
# 1234  4321
# 1234554321
def pattern12(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(j,end="")
        print("0"*(n-i),end="")
        for j in range(1,i+1):
            print("0"*(n-i),end="")
            print(j,end="")     
        print("")
n = int(input("Enter a number :"))
pattern12(n)