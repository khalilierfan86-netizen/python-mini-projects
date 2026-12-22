class Matrix:
    """Represent a 3x3 matrix and calculate row and column sums."""

    def __init__(self, mat):
        self.mat = mat

    def sum_rows(self):
        print("Row sums:")
        for i in range(3):
            row_sum = sum(self.mat[i])
            print(f"Row {i + 1}: {row_sum}")

    def sum_columns(self):
        print("Column sums:")
        for i in range(3):
            column_sum = sum(self.mat[j][i] for j in range(3))
            print(f"Column {i + 1}: {column_sum}")


def main():
    mat = []

    for _ in range(3):
        row = list(map(int, input().split()))
        mat.append(row)

    matrix = Matrix(mat)

    matrix.sum_rows()
    matrix.sum_columns()


if __name__ == "__main__":
    main()
