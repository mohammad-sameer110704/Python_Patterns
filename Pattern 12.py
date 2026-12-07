# 1        1
# 12      21
# 123    321
# 1234  4321
# 1234554321
def pattern12(n):
    width = n * 4  # Controls spacing between left and right halves

    for i in range(1, n + 1):
        left = ""
        for j in range(1, i + 1):
            left += str(j)
        right = ""
        for j in range(i, 0, -1):
            right += str(j)

        print(left.ljust(width) + right)
n = int(input("Enter a number :"))
pattern12(n)