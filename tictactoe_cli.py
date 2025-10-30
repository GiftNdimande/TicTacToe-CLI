#!/usr/bin/env python3
"""
tictactoe_cli.py
Simple Tic-Tac-Toe (3x3) in the terminal with Minimax AI.
Usage:
    python tictactoe_cli.py
Controls:
    - Enter positions 1..9 as shown in the board prompt.
    - You can choose to play as X (first) or O (second).
"""

import math
import random

# Board positions indexed 0..8:
#  1 | 2 | 3
#  4 | 5 | 6
#  7 | 8 | 9

def print_board(board):
    symbols = [c if c != ' ' else str(i+1) for i, c in enumerate(board)]
    print()
    print(f" {symbols[0]} | {symbols[1]} | {symbols[2]}")
    print("---+---+---")
    print(f" {symbols[3]} | {symbols[4]} | {symbols[5]}")
    print("---+---+---")
    print(f" {symbols[6]} | {symbols[7]} | {symbols[8]}")
    print()

def winner(board):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),  # rows
        (0,3,6),(1,4,7),(2,5,8),  # cols
        (0,4,8),(2,4,6)           # diags
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]
    if ' ' not in board:
        return 'Tie'
    return None

def available_moves(board):
    return [i for i, v in enumerate(board) if v == ' ']

def minimax(board, current_player, ai_player, human_player):
    # Returns (score, move_index)
    result = winner(board)
    if result == ai_player:
        return (1, None)
    elif result == human_player:
        return (-1, None)
    elif result == 'Tie':
        return (0, None)

    # current_player is either ai_player or human_player
    if current_player == ai_player:
        best_score = -math.inf
        best_move = None
        for move in available_moves(board):
            board[move] = ai_player
            score, _ = minimax(board, human_player, ai_player, human_player)
            board[move] = ' '
            if score > best_score:
                best_score = score
                best_move = move
        return (best_score, best_move)
    else:
        best_score = math.inf
        best_move = None
        for move in available_moves(board):
            board[move] = human_player
            score, _ = minimax(board, ai_player, ai_player, human_player)
            board[move] = ' '
            if score < best_score:
                best_score = score
                best_move = move
        return (best_score, best_move)

def ai_move(board, ai_player, human_player):
    # For early moves randomize slightly to vary games
    moves = available_moves(board)
    if len(moves) == 9:
        return random.choice(moves)
    score, move = minimax(board, ai_player, ai_player, human_player)
    return move

def human_turn(board, player):
    while True:
        try:
            pos = input(f"Player {player} — choose position (1-9): ").strip()
            if pos.lower() in ('q', 'quit', 'exit'):
                print("Goodbye!")
                exit(0)
            pos = int(pos) - 1
            if pos not in range(9):
                raise ValueError()
            if board[pos] != ' ':
                print("That square is already taken. Try again.")
                continue
            return pos
        except ValueError:
            print("Invalid input. Enter a number from 1 to 9, or 'q' to quit.")

def play_cli():
    print("Tic-Tac-Toe CLI — Play against the unbeatable AI (Minimax) or another human.")
    while True:
        mode = input("Choose mode: (1) Human vs AI, (2) Human vs Human  >>> ").strip()
        if mode in ('1','2'):
            break
        print("Enter 1 or 2.")
    human_first = True
    human_player = 'X'
    ai_player = 'O'
    if mode == '1':
        while True:
            choice = input("Play as X (first) or O (second)? Enter X or O >>> ").strip().upper()
            if choice in ('X','O'):
                human_player = choice
                ai_player = 'O' if choice == 'X' else 'X'
                human_first = (human_player == 'X')
                break
            print("Enter X or O.")
    else:
        print("Human vs Human selected.")

    board = [' '] * 9
    current = 'X'
    print_board(board)

    while True:
        if mode == '1' and current == ai_player:
            move = ai_move(board, ai_player, human_player)
            board[move] = ai_player
            print(f"AI ({ai_player}) chooses {move+1}")
        else:
            move = human_turn(board, current)
            board[move] = current

        print_board(board)
        w = winner(board)
        if w is not None:
            if w == 'Tie':
                print("It's a tie!")
            else:
                print(f"Player {w} wins!")
            break
        current = 'O' if current == 'X' else 'X'

    again = input("Play again? (y/n) >>> ").strip().lower()
    if again == 'y':
        play_cli()
    else:
        print("Thanks for playing!")

if __name__ == '__main__':
    play_cli()
