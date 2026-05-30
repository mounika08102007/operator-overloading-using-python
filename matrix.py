class Matrix:
    def __init__(self, matrix):
        self.matrix = matrix

    def __add__(self, other):
        result = []

        for i in range(len(self.matrix)):
            row = []
            for j in range(len(self.matrix[0])):
                row.append(self.matrix[i][j] + other.matrix[i][j])
            result.append(row)

        return Matrix(result)

    def __sub__(self, other):
        result = []

        for i in range(len(self.matrix)):
            row = []
            for j in range(len(self.matrix[0])):
                row.append(self.matrix[i][j] - other.matrix[i][j])
            result.append(row)

        return Matrix(result)

    def __mul__(self, other):
        result = [[0 for j in range(len(other.matrix[0]))]
                  for i in range(len(self.matrix))]

        for i in range(len(self.matrix)):
            for j in range(len(other.matrix[0])):
                for k in range(len(other.matrix)):
                    result[i][j] += self.matrix[i][k] * other.matrix[k][j]

        return Matrix(result)

    def display(self):
        for row in self.matrix:
            print(row)


# User Input
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter Matrix 1")
m1_data = []
for i in range(rows):
    row = list(map(int, input().split()))
    m1_data.append(row)

print("Enter Matrix 2")
m2_data = []
for i in range(rows):
    row = list(map(int, input().split()))
    m2_data.append(row)

m1 = Matrix(m1_data)
m2 = Matrix(m2_data)

print("Addition")
(m1 + m2).display()

print("Subtraction")
(m1 - m2).display()

print("Multiplication")
(m1 * m2).display()