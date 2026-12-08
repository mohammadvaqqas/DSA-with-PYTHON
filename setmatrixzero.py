# # BRUTE FORCE SOLUTION ----------------------------------->


# def matrix_inf(matrix, row, col) :
#     for i in range(0, len(matrix)) :
#         if matrix[i][col] != 0 :
#             matrix[i][col] = float("inf")
#     for j in range(0, len(matrix[0])) :
#         if matrix[row][j] !=0 :
#             matrix[row][j] = float("inf")

# rows = int(input("Enter number of rows : "))
# cols = int(input("Enter number of cols : "))

# matrix = []

# for i in range(0, rows):
#     row = list(map(int, input(f"Enter row {i+1}: ").split()))
#     matrix.append(row)


# m = len(matrix)
# n = len(matrix[0])
# for i in range(0, m) :
#     for j in range(0, n) :
#         if matrix[i][j] == 0 :
#             matrix_inf(matrix, i, j)
        
# for i in range(0, m) :
#     for j in range(0, n) :
#         if matrix[i][j] == float("inf"):
#             matrix[i][j] = 0
# print("Final Matrix:")

# for row in matrix:
#     print(*row)



# OPTIMAL SOLUTION ----------------------------------->



rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of cols: "))
matrix = []
for i in range(rows):
    row = list(map(int, input(f"Enter row {i+1}: ").split()))
    matrix.append(row)
r = len(matrix)
c = len(matrix[0])

row_track = [0 for _ in range(r)]
col_track = [0 for _ in range(c)]
for i in range(r):
    for j in range(c):
        if matrix[i][j] == 0:
            row_track[i] = -1
            col_track[j] = -1

for i in range(r):
    for j in range(c):
        if row_track[i] == -1 or col_track[j] == -1:
            matrix[i][j] = 0
print("Final Matrix:")

for row in matrix:
    print(*row)