from functools import lru_cache
WINS = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for i, j, k in WINS:
        if b[i] != " " and b[i] == b[j] == b[k]: return b[i]

@lru_cache(None)
def minimax(b, player):            # X maximizes, O minimizes
    w = winner(b)
    if w: return (1 if w == "X" else -1), None
    if " " not in b: return 0, None
    moves = []
    for i in range(9):
        if b[i] == " ":
            nxt = b[:i] + player + b[i+1:]
            moves.append((minimax(nxt, "O" if player == "X" else "X")[0], i))
    return (max if player == "X" else min)(moves, key=lambda m: m[0])

def show(b):
    for r in range(0, 9, 3):
        print(" | ".join(b[r+c] if b[r+c] != " " else str(r+c+1) for c in range(3)))
    print()

def play():
    b = " " * 9
    while not winner(b) and " " in b:
        show(b)
        move = input("Your move (O), 1-9: ")
        if move not in "123456789" or len(move) != 1 or b[int(move)-1] != " ":
            print("Invalid move"); continue
        i = int(move) - 1
        b = b[:i] + "O" + b[i+1:]
        if not winner(b) and " " in b:
            j = minimax(b, "X")[1]
            b = b[:j] + "X" + b[j+1:]
    show(b)
    print("Winner:", winner(b) or "Draw")

if __name__ == "__main__":
    play()
