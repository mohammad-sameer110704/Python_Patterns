# A
# BB
# CCC
# DDDD
# EEEEE
def pattern16(n):
    if n < 1 :
        print("Enter a valid input, Input must be greater than 0 ")
    for i in range(1,n+1):
        print(chr(64+i)*i)
n = int(input("Enter a Number greater than 0 : "))
pattern16(n)