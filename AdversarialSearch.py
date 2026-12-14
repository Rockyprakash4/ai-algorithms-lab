#Adversarial Search – Tic-Tac-Toe using Minimax Algorithm
board = [str(i) for i in range(9)]
WINS = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def is_win(b, p):
    return any(b[x] == b[y] == b[z] == p for x, y, z in WINS)

def minimax(b, is_ai):
    if is_win(b, 'O'): return 1
    if is_win(b, 'X'): return -1
    empty = [i for i in range(9) if b[i] not in 'XO']
    if not empty: return 0
    scores = [minimax(b[:i] + ['O' if is_ai else 'X'] + b[i+1:], not is_ai) for i in empty]
    return max(scores) if is_ai else min(scores)

while any(c not in 'XO' for c in board):
    print(f"\n{board[0]}|{board[1]}|{board[2]}\n-+-+-\n{board[3]}|{board[4]}|{board[5]}\n-+-+-\n{board[6]}|{board[7]}|{board[8]}")
    if is_win(board, 'O'): print("AI Wins!"); break
    if is_win(board, 'X'): print("You Win!"); break

    board[int(input("Enter move (0-8): "))] = 'X'
    empty = [i for i in range(9) if board[i] not in 'XO']
    if empty and not is_win(board, 'X'):
        best = max(empty, key=lambda i: minimax(board[:i] + ['O'] + board[i+1:], False))
        board[best] = 'O'
else:
    print("It's a Draw!")