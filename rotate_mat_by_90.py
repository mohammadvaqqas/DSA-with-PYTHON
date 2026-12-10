# BRUTE FORCE SOLUTION -------------------------------------------------------------->


# rows = int(input("Enter number of rows : "))
# cols = int(input("Enter number of column : "))

# matrix = []
# for i in range(rows):
#     row = list(map(int, input(f"Enter row {i+1}: ").split()))
#     matrix.append(row)

# result = [[0 for _ in range(rows)] for _ in range(cols)]
# for i in range (0, rows) :
#     for j in range(0, cols) :
#         result [j][rows - i - 1] = matrix[i][j]

# matrix = result
# for row in matrix :
#     print(*row)




# OPTIMAL SOLUTION ---------------------------------------------------------------------->


rows = int(input("Enter number of rows : "))
cols = int(input("Enter number of column : "))

matrix = []
for i in range(rows):
    row = list(map(int, input(f"Enter row {i+1}: ").split()))
    matrix.append(row)

for i in range(0, rows) :
    for j in range(i + 1, cols) :
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
            

for row in matrix :
    row.reverse()
    print(*row)