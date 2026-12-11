class Board:
    def __init__(self, target: int, ladders: dict[int, int] = None, snakes: dict[int, int] = None):
        self.target = target
        self.snakes = snakes or dict()
        self.ladders = ladders or dict()


def _handle_jump(jump_dict, cand_square, visited_squares, next_level):
    cand_square = jump_dict[cand_square]
    if cand_square not in visited_squares:
        visited_squares.add(cand_square)
        next_level.append(cand_square)


def _get_min_rolls(board: Board, curr_level: [int], visited_squares: set, die_rolls: int) -> int:
    """
    1. Recursive BFS using two frontier lists: curr_level
       and next_level. Recursing into individual candidate
       squares instead would constitute DFS.

    2. BFS is preferable because every edge has equal cost
       (one dice roll). The first time we reach the target,
       we are guaranteed to have found the shortest path.
       DFS may explore longer paths first.

    3. Assumes that no snake or ladder destination is also
       the origin of another snake or ladder.

       If overlapping endpoints are allowed, and only one
       jump is permitted per dice roll, resolve the jump
       before checking or updating visited_squares.

    Time complexity: O(N)
    Space complexity: O(N)
    """

    if board.target in curr_level:
        return die_rolls

    next_level = []

    for square in curr_level:
        for die_face in range(1, 7):
            cand_square = square + die_face
            if cand_square > board.target or cand_square in visited_squares:
                continue
            else:
                visited_squares.add(cand_square)

                if cand_square in board.ladders:
                    _handle_jump(board.ladders, cand_square, visited_squares, next_level)
                elif cand_square in board.snakes:
                    _handle_jump(board.snakes, cand_square, visited_squares, next_level)
                else:
                    next_level.append(cand_square)

    if len(next_level) > 0:
        return _get_min_rolls(board, next_level, visited_squares, die_rolls + 1)
    else:
        return -1


def get_min_rolls(board: Board) -> int:

    # don't re-explore squares
    visited_squares = set()
    visited_squares.add(1)

    next_level = [1]
    die_rolls = 0

    return _get_min_rolls(board, next_level, visited_squares, die_rolls)


if __name__ == "__main__":

    board = Board(1)
    print(get_min_rolls(board))

    board = Board(9)
    print(get_min_rolls(board))

    board = Board(16)
    print(get_min_rolls(board))

    board = Board(17)
    print(get_min_rolls(board))

    board = Board(21)
    print(get_min_rolls(board))

    board = Board(25, {4: 21})
    print(get_min_rolls(board))

