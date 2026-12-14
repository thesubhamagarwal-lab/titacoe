
import simplegui
import random

CELL = 50

snakes = {
    99: 41, 95: 75, 87: 24,
    64: 36, 48: 19, 32: 10
}

ladders = {
    4: 25, 13: 46, 21: 39,
    33: 68, 52: 72, 70: 92
}

positions = [0, 0]
turn = 0
dice = 0
winner = None
message = "Your turn! Roll the dice."

def coordinates(n):
    row = (n - 1) // 10
    col = (n - 1) % 10

    if row % 2 == 1:
        col = 9 - col

    return (col * CELL + 25,
            (9 - row) * CELL + 25)

def play():
    global turn, dice, winner, message

    if winner is not None:
        return

    dice = random.randint(1, 6)
    name = "You" if turn == 0 else "Computer"
    new_pos = positions[turn] + dice

    message = name + " rolled " + str(dice)

    if new_pos <= 100:
        if new_pos in snakes:
            new_pos = snakes[new_pos]
            message += " - Snake!"

        elif new_pos in ladders:
            new_pos = ladders[new_pos]
            message += " - Ladder!"

        positions[turn] = new_pos

    else:
        message += " - Overshoot!"

    if positions[turn] == 100:
        winner = turn
        message = "You win!" if turn == 0 else "Computer wins!"
        return

    turn = 1 - turn

def roll():
    if turn == 0 and winner is None:
        play()
        if winner is None:
            timer.start()

def computer_turn():
    timer.stop()
    if turn == 1 and winner is None:
        play()

def restart():
    global positions, turn, dice, winner, message
    timer.stop()
    positions = [0, 0]
    turn = 0
    dice = 0
    winner = None
    message = "Your turn! Roll the dice."

def draw_ladder(canvas, start, end):
    x1, y1 = coordinates(start)
    x2, y2 = coordinates(end)

    for offset in [-5, 5]:
        canvas.draw_line(
            (x1 + offset, y1),
            (x2 + offset, y2), 3, "Green")

    for i in range(11):
        t = i / 10.0
        x = x1 + (x2 - x1) * t
        y = y1 + (y2 - y1) * t

        canvas.draw_line(
            (x - 5, y), (x + 5, y),
            3, "Green")

def draw_snake(canvas, start, end):
    x1, y1 = coordinates(start)
    x2, y2 = coordinates(end)

    points = [(x1, y1)]

    for i in range(1, 12):
        t = i / 12.0
        x = x1 + (x2 - x1) * t
        y = y1 + (y2 - y1) * t
        x += 9 if i % 2 == 0 else -9
        points.append((x, y))

    points.append((x2, y2))

    canvas.draw_polyline(points, 6, "DarkRed")
    canvas.draw_circle((x1, y1), 9,
                       1, "Red", "Red")
    canvas.draw_circle((x1-3, y1-2),
                       2, 1, "White", "White")
    canvas.draw_circle((x1+3, y1-2),
                       2, 1, "White", "White")

def draw(canvas):
    # Draw the 100-square board
    for n in range(1, 101):
        x, y = coordinates(n)

        color = "#FDE68A" if n % 2 == 0 else "#BFDBFE"

        if n == 100:
            color = "Gold"

        canvas.draw_polygon(
            [(x-25, y-25), (x+25, y-25),
             (x+25, y+25), (x-25, y+25)],
            1, "Gray", color)

        canvas.draw_text(str(n),
                         (x-21, y-10), 12, "Black")

    # Draw ladders and snakes
    for start in ladders:
        draw_ladder(canvas, start, ladders[start])

    for start in snakes:
        draw_snake(canvas, start, snakes[start])

    # Draw player tokens
    colors = ["Blue", "Purple"]

    for i in range(2):
        if positions[i] > 0:
            x, y = coordinates(positions[i])

            canvas.draw_circle(
                (x-10+i*20, y+10),
                9, 2, "White", colors[i])

    # Scoreboard
    canvas.draw_text(
        "You: " + str(positions[0]),
        (10, 525), 20, "Cyan")

    canvas.draw_text(
        "Computer: " + str(positions[1]),
        (175, 525), 20, "Magenta")

    canvas.draw_text(
        "Dice: " + str(dice),
        (390, 525), 20, "White")

    canvas.draw_text(message,
                     (10, 555), 20, "Yellow")

    if winner is None:
        status = "Your turn" if turn == 0 else "Computer's turn"
        canvas.draw_text(status,
                         (10, 585), 20, "White")

frame = simplegui.create_frame(
    "Snakes and Ladders", 500, 600)

frame.set_canvas_background("#101827")
frame.set_draw_handler(draw)

frame.add_button("Roll Dice", roll, 150)
frame.add_button("Restart Game", restart, 150)
frame.add_label("Blue: You")
frame.add_label("Purple: Computer")
frame.add_label("Green: Ladders")
frame.add_label("Red: Snakes")

timer = simplegui.create_timer(1000, computer_turn)

frame.start()
