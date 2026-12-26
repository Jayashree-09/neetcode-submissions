class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []
        board = [["."] * n for _ in range(n)]

        cols = set()
        diag1 = set()
        diag2 = set()

        def backtrack(rows):
            if rows == n:
                result.append(["".join(r) for r in board])
                return

            for col in range(n):
                d1 = rows - col
                d2 = rows + col

                if (col in cols or d1 in diag1 or d2 in diag2):
                    continue

                board[rows][col] = "Q"
                cols.add(col)
                diag1.add(d1)
                diag2.add(d2)

                backtrack(rows + 1)

                board[rows][col] = "."
                cols.remove(col)
                diag1.remove(d1)
                diag2.remove(d2)
        backtrack(0)
        return result        

