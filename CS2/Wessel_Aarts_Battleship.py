"""
Flower Box:

Name: W. Aarts
Description: Battleships game in form of dots, dots are hidden in a 5x5 grid. User has 10 turns and 5 dots. User plays against a machine. 
 Imported play_sound from pygame to set volume, call the download and set delay. 
Bonus: Sound player
Date: 11/29/26
Log: 11/1/2026 Initial version
    finalized day before testing: 11/29/26

     
     Repairs:
"""



import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"   # hides pygame hello message
import random
import pygame

pygame.init()
pygame.mixer.init()


#ship = "🚢"
#Hit = "💥"
#Miss = "💧"

HIT_SOUND = "explosion_x.wav"
MISS_SOUND = "splash2.wav"
SHOT_SOUND = "gunshot_echo.wav"

numdots = 5                                      
turns = 10
user_board = [[" "] * 5 for i in range(5)]       # my ships, make a row of 5 and then makes a lisyt of 5 lists.
machine_board = [[" "] * 5 for i in range(5)]    # computer's ships


def play_sound(file):                                   # imported from pygame
    """
    Description: plays a sound and waits 1 second.
    Parameters: file, the sound file name
    Returns: 
    """
    if file == "":
        return
    sfx = pygame.mixer.Sound(file)                     
    sfx.set_volume(0.7)
    sfx.play()
    pygame.time.delay(1000)


def play_sound_hit():
    """
    Description: Plays the hit sound.
    Parameters: none
    Returns: 
    """
    play_sound(HIT_SOUND)


def play_sound_miss():
    """
    Description: Plays the miss sound.
    Parameters: none
    Returns: 
    """
    play_sound(MISS_SOUND)


def play_sound_shot():
    """
    Description: Plays the gunshot sound.
    Parameters none
    Returns: 
    """
    play_sound(SHOT_SOUND)


def print_board(board, revealdots=False):
    """
    Description: Prints the board. Hides ships unless revealdots is True.
    Parameters: board, revealdots
    Returns: 
    """
    print("   1   2   3   4   5")
    for i in range(len(board)):
        row = []
        for cell in board[i]:
            if cell == "🚢" and not revealdots:   # hide ships reverses the false
                cell = " "
            row.append(f" {cell} ")              #spacing
        print(f"{i+1} " + "|".join(row))
        if i < len(board) - 1:                   #no line after last row
            print("  ---|---|---|---|---")


def is_valid_cell(move):
    """
    Description: Checks if the input is 2 digits from 1 to 5 or if input fits into correct row or col.
    Parameters: move what the user typed
    Returns: True or false
    """
    return len(move) == 2 and move[0] in "12345" and move[1] in "12345"     # check its two digits, check first digit, check second digit.


def placedots_machine(board, numdots, cell):
    """
    Description: Places the computer's ships randomly.
    Parameters: board, numdots, cell
    Returns: 
    """
    dots = [cell] * numdots + [" "] * (25 - numdots)   # 25 blank - 5 dots, tells how mahy blanks vs how many ships. then 20 blanks
    random.shuffle(dots)
    M = 0
    for i in range(5):
        for j in range(5):
            board[i][j] = dots[M]
            M = M + 1


def placedots_user(board, numdots, cell):
    """
    Description: Lets the user place their ships.
    Parameters: board, numdots, cell
    Returns: 
    """
    placed = 0
    while placed < numdots:
        print_board(board, True)
        move = input(f"Place ship {placed + 1} of {numdots} (like 23): ")
        if not is_valid_cell(move):
            print("Invalid spot, try again.")
            continue
        row = int(move[0]) - 1                   # -1 because double array starts at 0
        col = int(move[1]) - 1
        if board[row][col] == cell:
            print("You already have a ship there.")
            continue
        board[row][col] = cell
        placed = placed + 1


def get_shot(board):
    """
    Description: Asks the user where to shoot.
    Parameters: board, the computer's board
    Returns: row, col
    """
    while True:
        move = input("Where do you want to shoot (like 23)? ")
        if not is_valid_cell(move):   
            print("Invalid spot, try again.")
            continue
        row = int(move[0]) - 1 
        col = int(move[1]) - 1
        if board[row][col] in ("💥", "💧"):
            print("You already shot there.")
            continue
        return row, col


def machine_shot(board):
    """
    Description: Picks a random spot the computer hasn't shot yet.
    Parameters: board, the user's board
    Returns: row, col
    """
    while True:
        row = random.randint(0, 4)  
        col = random.randint(0, 4)
        if board[row][col] not in ("💥", "💧"):
            return row, col


def fire_shot(board, row, col):
    """
    Description: Shoots aspot and marks it hit or miss.
    Parameters: board, row, col
    Returns: "hit" or "miss"
    """
    play_sound_shot()
    if board[row][col] == "🚢":
        board[row][col] = "💥"     
        return "hit"
    else:
        board[row][col] = "💧"
        return "miss"


def report_result(result):
    """
    Description Prints hit or miss and plays the sound.
    Parameters: result
    Returns: 
    """
    if result == "hit":
        print("HIT!!!!!! 💥")
        play_sound_hit()
    else:
        print("MISS!!! 💧")
        play_sound_miss()


def show_boards(turns):
    """
    Description: Shows both boards and turns left.
    Parameters: turns
    Returns
    """
    print("YOUR BOARD:")
    print_board(user_board, True)
    print("COMPUTER'S BOARD:")
    print_board(machine_board)
    print(f"Turns left: {turns}")


def player_turn():
    """
    Description: The user's turn.
    Parameters: none
    Returns: 1 if hit, 0 if miss
    """
    row, col = get_shot(machine_board)
    result = fire_shot(machine_board, row, col)
    print("You:", end=" ")                       # keeps result on same line
    report_result(result)
    return 1 if result == "hit" else 0


def machine_turn():
    """
    Description: The computer's turn.
    Parameters: none
    Returns: 1 if hit, 0 if miss
    """
    row, col = machine_shot(user_board)
    result = fire_shot(user_board, row, col)
    print(f"Computer shot {row+1}{col+1}:", end=" ")    # turns result in same line + brings it to 1,2,3,4,5
    report_result(result)
    return 1 if result == "hit" else 0


def is_game_over(turns, user_hits, machine_hits):
    """
    Description: Checks if someone won or turns ran out.
    Parameters: turns, user_hits, machine_hits
    Returns: True or False
    """
    return user_hits == numdots or machine_hits == numdots or turns == 0


def end_game(user_hits, machine_hits):
    """
    Description: Shows the computer's ships and who won.
    Parameters: user_hits, machine_hits
    Returns
    """
    print("Computer's dots were here:")
    print_board(machine_board, True)
    if user_hits == numdots:
        print("YOU WIN! 💥")
    elif machine_hits == numdots:
        print("THE COMPUTER WINS! 💥")
    else:
        print(f"Out of turns! You hit {user_hits}, computer hit {machine_hits}")



placedots_user(user_board, numdots, "🚢")
placedots_machine(machine_board, numdots, "🚢")
user_hits = 0
machine_hits = 0
while not is_game_over(turns, user_hits, machine_hits): 
    show_boards(turns)
    user_hits += player_turn()
    if user_hits == numdots:                     # stop so computer doesn't shoot after win
        break
    machine_hits += machine_turn()
    turns -= 1
end_game(user_hits, machine_hits)