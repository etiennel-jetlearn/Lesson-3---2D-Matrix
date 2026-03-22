matrixprime = [[10,11,12],[13,14,15],[16,17,18],[19,20,21]]
print(matrixprime[1][2])
print(matrixprime[3][2])

matrixprime[1][1] = 10
print(matrixprime[1][1])

matrix = []
for row in matrix:
    for col in matrix:
        print(col,end = " ")
    print(" ")

rows = int(input("Enter number of rows:"))
cols = int(input("Enter number of columns:"))
for i in range(rows):
    row = []
    for j in range(cols):
        #val = int(input(f"Enter element at ({i},{j}):""))
        val = int(input("Enter element at {},{}:".format(i,j)))
        row.append(val)
    matrix.append(row)

print("Your 2D List:")
for row in matrix:
    print(row)