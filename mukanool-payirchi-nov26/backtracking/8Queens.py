board = [[0 for _ in range(8)] for _ in range(8)]


def print_board(board):
    for row_index, row in enumerate(board):
        line = []

        for col_index, cell in enumerate(row):
            if cell == 1:
                line.append("♛")
            elif (row_index + col_index) % 2 == 0:
                line.append("□")
            else:
                line.append("■")

        print(" ".join(line))


def _is_valid_position(board, row, col):
    size = len(board)

    # Check horizontally across the row
    for c in range(size):
        if board[row][c] == 1:
            return False

    # Check vertically down the column
    for r in range(size):
        if board[r][col] == 1:
            return False

    # Check all diagonal positions
    for r in range(size):
        for c in range(size):
            if board[r][c] == 1 and abs(r - row) == abs(c - col):
                return False

    return True


def _solve_queens_rec(board, col) -> bool:
    for pos in range(8):
        if _is_valid_position(board, pos, col):
            board[pos][col] = 1
            if col < 7:
                subsequent_solved = _solve_queens_rec(board, col + 1)
                if subsequent_solved:
                    return True
                else:
                    board[pos][col] = 0
            else:
                return True

    return False


def solve_queens(board):
    return _solve_queens_rec(board, 0)


if __name__ == "__main__":
    solve_queens(board)
    print_board(board)
