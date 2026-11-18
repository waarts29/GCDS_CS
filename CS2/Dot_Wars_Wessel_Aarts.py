import random
#🚢  ships for User
#💥 hit ships for both machine and user\
#💧 if miss
# 
# use hit in fireshot and get shot and ny shooting tso it connects

def print_board(board, revealdots=False):
    print("   1   2   3   4   5")
    for i in range(len(board)):
        row = []
        for cell in board[i]:
            if cell == "S" and not revealdots:
                cell = " "
            row.append(f" {cell} ")
        print(f"{i+1} " + "|".join(row))
        if i < len(board) - 1:
            print("  ---|---|---|---|---")
            #add hits and misses
print(print_board)

def is_valid_cell(move):
    # only for two lketter thingy
    return len(move) == 2 and move[0] in "12345" and move[1] in "12345"


def placedots_machine(board, numdots, cell):
    dots = [cell] * numdots + [" "] * (25 - numdots)
    random.shuffle(dots)
    M = 0
    for i in range(5):
        for j in range(5):
            board[i][j] = dots[M]
            M = M + 1


def placedots_user(board, numdots, cell):
    placed = 0
    while placed < numdots:
        print_board(board, True)
        move = input(f"Place ship {placed + 1} of {numdots} (row then column, like 23): ")

        if not is_valid_cell(move):
            print("Invalid spot, try again.")
            continue

        row = int(move[0]) - 1
        col = int(move[1]) - 1

        if board[row][col] == cell:
            print("You already have a ship there.")
            continue

        board[row][col] = cell
        placed = placed + 1

    print_board(board, True)

#def get_shot(row, col):



