class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:

        m = len(matrix)
        n = len(matrix[0])

        firstRow = False
        firstCol = False

        # Check first row
        for j in range(n):
            if matrix[0][j] == 0:
                firstRow = True

        # Check first column
        for i in range(m):
            if matrix[i][0] == 0:
                firstCol = True

        # Mark rows and columns
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        # Set marked rows to zero
        for i in range(1, m):
            if matrix[i][0] == 0:
                for j in range(1, n):
                    matrix[i][j] = 0

        # Set marked columns to zero
        for j in range(1, n):
            if matrix[0][j] == 0:
                for i in range(1, m):
                    matrix[i][j] = 0

        # Set first row to zero
        if firstRow:
            for j in range(n):
                matrix[0][j] = 0

        # Set first column to zero
        if firstCol:
            for i in range(m):
                matrix[i][0] = 0

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna