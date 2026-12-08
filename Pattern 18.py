# E 
# D E 
# C D E 
# B C D E 
# A B C D E
def pattern18(n):
    if n < 0 :
        print("Enter a number greater than 0 ")
    for i in range(1,n+1):
        for j in range(i):
            print(chr(64+n-j),end=" ")
        print(" ")
n = int(input())
pattern18(n)

