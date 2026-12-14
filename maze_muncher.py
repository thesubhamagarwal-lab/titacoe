
import simplegui
import random
import math

CELL = 30

MAZE = [
    "###############",
    "#o...........o#",
    "#.###.###.###.#",
    "#.............#",
    "#.##.#.#.#.##.#",
    "#....#.#.#....#",
    "####.......####",
    "#....#.#.#....#",
    "#.##.#.#.#.##.#",
    "#.............#",
    "#.###.###.###.#",
    "#o...........o#",
    "###############"
]

ROWS = len(MAZE)
COLS = len(MAZE[0])
WIDTH = COLS * CELL
HEIGHT = ROWS * CELL

START = (7, 11)
GHOST_START = [(7, 6), (6, 6), (8, 6)]
COLORS = ["Red", "Pink", "Cyan"]

player = START
ghosts = GHOST_START[:]
pellets = {}
direction = (0, 0)
score = 0
lives = 3
power = 0
ticks = 0
status = "Ready"

MOVES = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def restart():
    global player, ghosts, pellets, direction
    global score, lives, power, ticks, status

    player = START
    ghosts = GHOST_START[:]
    direction = (0, 0)
    score = 0
    lives = 3
    power = 0
    ticks = 0
    status = "Ready"
    pellets = {}

    for y in range(ROWS):
        for x in range(COLS):
            if MAZE[y][x] in [".", "o"]:
                pellets[(x, y)] = MAZE[y][x]

    if START in pellets:
        del pellets[START]

def valid(pos):
    x, y = pos

    return (0 <= x < COLS and
            0 <= y < ROWS and
            MAZE[y][x] != "#")

def move(pos, d):
    return (pos[0] + d[0], pos[1] + d[1])

def center(pos):
    return (pos[0]*CELL + CELL/2,
            pos[1]*CELL + CELL/2)

def distance(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def keydown(key):
    global direction, status

    if status in ["Game Over", "You Win"]:
        return

    keys = {
        simplegui.KEY_MAP["up"]: (0, -1),
        simplegui.KEY_MAP["down"]: (0, 1),
        simplegui.KEY_MAP["left"]: (-1, 0),
        simplegui.KEY_MAP["right"]: (1, 0)
    }

    if key in keys:
        direction = keys[key]
        status = "Playing"

def collision():
    global player, ghosts, lives
    global score, power, direction, status

    for i in range(len(ghosts)):
        if player == ghosts[i]:
            if power > 0:
                score += 200
                ghosts[i] = GHOST_START[i]
            else:
                lives -= 1
                player = START
                ghosts = GHOST_START[:]
                direction = (0, 0)
                power = 0

                if lives == 0:
                    status = "Game Over"
                else:
                    status = "Ready"

                return True

    return False

def update():
    global player, ghosts, score
    global power, ticks, status

    if status != "Playing":
        return

    ticks += 1

    if power > 0:
        power -= 1

    target = move(player, direction)

    if valid(target):
        player = target

    if player in pellets:
        if pellets[player] == "o":
            score += 50
            power = 40
        else:
            score += 10

        del pellets[player]

    if collision():
        return

    if not pellets:
        status = "You Win"
        return

    # Ghosts move slower than the player
    if ticks % 2 == 0:
        for i in range(len(ghosts)):
            options = []

            for d in MOVES:
                target = move(ghosts[i], d)

                if valid(target):
                    options.append(target)

            if options:
                random.shuffle(options)

                if power > 0:
                    ghosts[i] = max(
                        options,
                        key=lambda p: distance(p, player))
                elif random.random() < 0.65:
                    ghosts[i] = min(
                        options,
                        key=lambda p: distance(p, player))
                else:
                    ghosts[i] = random.choice(options)

    collision()

def draw(canvas):
    # Draw maze walls
    for y in range(ROWS):
        for x in range(COLS):
            if MAZE[y][x] == "#":
                a = x * CELL
                b = y * CELL

                canvas.draw_polygon(
                    [(a, b), (a+CELL, b),
                     (a+CELL, b+CELL), (a, b+CELL)],
                    2, "#4169E1", "#172554")

    # Draw pellets
    for pos in pellets:
        radius = 6 if pellets[pos] == "o" else 2.5

        canvas.draw_circle(
            center(pos), radius,
            1, "White", "White")

    # Draw player
    x, y = center(player)

    canvas.draw_circle(
        (x, y), 12, 1, "Yellow", "Yellow")

    # Animated mouth
    if ticks % 2 == 0:
        angle = math.atan2(direction[1], direction[0])

        canvas.draw_polygon(
            [(x, y),
             (x+14*math.cos(angle-0.5),
              y+14*math.sin(angle-0.5)),
             (x+14*math.cos(angle+0.5),
              y+14*math.sin(angle+0.5))],
            1, "Black", "Black")

    # Draw ghosts
    for i in range(len(ghosts)):
        x, y = center(ghosts[i])
        color = "Blue" if power > 0 else COLORS[i]

        canvas.draw_circle(
            (x, y-3), 11, 1, color, color)

        canvas.draw_polygon(
            [(x-11, y), (x+11, y),
             (x+11, y+12), (x+5, y+7),
             (x, y+12), (x-5, y+7),
             (x-11, y+12)],
            1, color, color)

        for offset in [-4, 4]:
            canvas.draw_circle(
                (x+offset, y-4), 3,
                1, "White", "White")

            canvas.draw_circle(
                (x+offset+1, y-4), 1.5,
                1, "Black", "Black")

    # Scoreboard
    canvas.draw_text(
        "Score: " + str(score),
        (10, HEIGHT+25), 20, "White")

    canvas.draw_text(
        "Lives: " + str(lives),
        (330, HEIGHT+25), 20, "Yellow")

    if power > 0:
        canvas.draw_text(
            "POWER MODE",
            (150, HEIGHT+50), 20, "Cyan")

    if status != "Playing":
        message = status

        if status == "Ready":
            message = "Press an arrow key"

        canvas.draw_polygon(
            [(35, 165), (415, 165),
             (415, 220), (35, 220)],
            2, "Yellow", "Black")

        canvas.draw_text(
            message, (65, 200), 30, "Yellow")

frame = simplegui.create_frame(
    "Maze Muncher", WIDTH, HEIGHT+65)

frame.set_canvas_background("Black")
frame.set_draw_handler(draw)
frame.set_keydown_handler(keydown)
frame.add_button("Restart Game", restart, 150)
frame.add_label("Arrow keys to move")
frame.add_label("Collect all pellets")
frame.add_label("Avoid the ghosts")
frame.add_label("Large pellets give power")

timer = simplegui.create_timer(150, update)

restart()
frame.start()
timer.start()
