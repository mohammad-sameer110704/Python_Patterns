# * * * * * 
# * * * * 
# * * * 
# * * 
# *
def pattern10(n):
    if n < 0 :
        return print("Invalid input, Enter a number greater then 0 ")
    for i in range(1,n+1):
        print("* "*i)
    for i in range(1,n):
        print("* "*(n-i))
n = int(input("Enter a number greater than 0 : "))
pattern10(n)