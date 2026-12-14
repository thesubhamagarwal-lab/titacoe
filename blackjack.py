
import simplegui
import random

SUITS = ["H", "D", "C", "S"]
RANKS = ["A", "2", "3", "4", "5", "6",
         "7", "8", "9", "10", "J", "Q", "K"]

deck = []
player = []
dealer = []
active = False
message = ""
wins = 0
losses = 0
draws = 0

def value(hand):
    total = 0
    aces = 0

    for rank, suit in hand:
        if rank == "A":
            total += 1
            aces += 1
        elif rank in ["J", "Q", "K"]:
            total += 10
        else:
            total += int(rank)

    while aces > 0 and total + 10 <= 21:
        total += 10
        aces -= 1

    return total

def finish(result):
    global active, message, wins, losses, draws

    active = False

    if result == "win":
        wins += 1
        message = "You win!"
    elif result == "loss":
        losses += 1
        message = "Dealer wins!"
    else:
        draws += 1
        message = "Push! It is a draw."

def deal():
    global deck, player, dealer, active, message

    if active:
        return

    deck = [(r, s) for s in SUITS for r in RANKS]
    random.shuffle(deck)

    player = [deck.pop(), deck.pop()]
    dealer = [deck.pop(), deck.pop()]

    active = True
    message = "Hit or Stand?"

    if value(player) == 21:
        if value(dealer) == 21:
            finish("draw")
        else:
            finish("win")
            message = "Blackjack! You win!"
    elif value(dealer) == 21:
        finish("loss")
        message = "Dealer has Blackjack!"

def hit():
    global message

    if not active:
        return

    player.append(deck.pop())

    if value(player) > 21:
        finish("loss")
        message = "Bust! Dealer wins."
    elif value(player) == 21:
        stand()

def stand():
    if not active:
        return

    while value(dealer) < 17:
        dealer.append(deck.pop())

    p = value(player)
    d = value(dealer)

    if d > 21 or p > d:
        finish("win")
    elif d > p:
        finish("loss")
    else:
        finish("draw")

def draw_card(canvas, card, x, y, hidden=False):
    color = "#243B80" if hidden else "White"

    canvas.draw_polygon(
        [(x, y), (x+55, y),
         (x+55, y+80), (x, y+80)],
        2, "Black", color)

    if hidden:
        canvas.draw_text("?", (x+17, y+52),
                         32, "White")
    else:
        rank, suit = card

        ink = "Red" if suit in ["H", "D"] else "Black"

        canvas.draw_text(rank, (x+6, y+25),
                         20, ink)

        canvas.draw_text(suit, (x+15, y+60),
                         30, ink)

def draw(canvas):
    canvas.draw_text("BLACKJACK",
                     (175, 40), 36, "Gold")

    dealer_score = "?" if active else str(value(dealer))

    canvas.draw_text("Dealer: " + dealer_score,
                     (20, 85), 22, "White")

    for i in range(len(dealer)):
        draw_card(canvas, dealer[i],
                  20+i*40, 100, active and i == 0)

    canvas.draw_text("Player: " + str(value(player)),
                     (20, 230), 22, "White")

    for i in range(len(player)):
        draw_card(canvas, player[i],
                  20+i*40, 245)

    canvas.draw_text(message,
                     (20, 375), 26, "Yellow")

    stats = ("Wins: " + str(wins) +
             "   Losses: " + str(losses) +
             "   Draws: " + str(draws))

    canvas.draw_text(stats,
                     (20, 425), 20, "White")

def reset():
    global active, wins, losses, draws

    active = False
    wins = 0
    losses = 0
    draws = 0
    deal()

frame = simplegui.create_frame("Blackjack", 550, 450)
frame.set_canvas_background("#14532D")

frame.add_button("New Deal", deal, 150)
frame.add_button("Hit", hit, 150)
frame.add_button("Stand", stand, 150)
frame.add_button("Reset Game", reset, 150)

frame.add_label("H - Hearts")
frame.add_label("D - Diamonds")
frame.add_label("C - Clubs")
frame.add_label("S - Spades")

frame.set_draw_handler(draw)

deal()
frame.start()
