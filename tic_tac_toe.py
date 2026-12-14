
import simplegui

# Game variables
board = [""] * 9
player = "X"
winner = None

# Winning combinations
wins = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def check_winner():
    for a, b, c in wins:
        if board[a] == board[b] == board[c] != "":
            return board[a]

    if "" not in board:
        return "Draw"

    return None

def mouse_click(pos):
    global player, winner

    if winner is not None or pos[1] >= 300:
        return

    col = int(pos[0] // 100)
    row = int(pos[1] // 100)
    index = row * 3 + col

    if board[index] == "":
        board[index] = player
        winner = check_winner()

        if winner is None:
            player = "O" if player == "X" else "X"

def restart():
    global board, player, winner
    board = [""] * 9
    player = "X"
    winner = None

def draw(canvas):
    # Draw grid
    for i in range(1, 3):
        canvas.draw_line((i * 100, 0),
                         (i * 100, 300), 3, "White")
        canvas.draw_line((0, i * 100),
                         (300, i * 100), 3, "White")

    # Draw X and O
    for i in range(9):
        x = (i % 3) * 100
        y = (i // 3) * 100

        if board[i] == "X":
            canvas.draw_line((x + 25, y + 25),
                             (x + 75, y + 75), 7, "Cyan")
            canvas.draw_line((x + 75, y + 25),
                             (x + 25, y + 75), 7, "Cyan")

        elif board[i] == "O":
            canvas.draw_circle((x + 50, y + 50),
                               30, 7, "Orange")

    # Display game status
    if winner == "Draw":
        message = "It's a draw!"
        color = "Yellow"
    elif winner:
        message = "Player " + winner + " wins!"
        color = "Lime"
    else:
        message = "Player " + player + "'s turn"
        color = "White"

    canvas.draw_text(message, (65, 340), 24, color)

# Create game window
frame = simplegui.create_frame("Tic-Tac-Toe", 300, 360)
frame.set_canvas_background("#101827")
frame.set_draw_handler(draw)
frame.set_mouseclick_handler(mouse_click)
frame.add_button("Restart Game", restart, 150)
frame.start()
