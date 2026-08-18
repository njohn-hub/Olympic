import turtle


# ============================================================
# CONFIGURATION
# ============================================================

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500

BACKGROUND_COLOR = "#f5f5f5"
RING_WIDTH = 8
RING_RADIUS = 70

DRAW_SPEED = 5


# ============================================================
# SCREEN SETUP
# ============================================================

screen = turtle.Screen()
screen.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen.title("Olympic Rings - Python Turtle")
screen.bgcolor(BACKGROUND_COLOR)

# Prevent automatic animation updates
screen.tracer(False)


# ============================================================
# TURTLE SETUP
# ============================================================

pen = turtle.Turtle()

pen.hideturtle()
pen.speed(DRAW_SPEED)
pen.pensize(RING_WIDTH)
pen.penup()


# ============================================================
# DRAW RING FUNCTION
# ============================================================

def draw_ring(color, x, y):
    """
    Draw a single Olympic-style ring.

    Parameters:
        color: Ring color
        x: X coordinate
        y: Y coordinate
    """

    pen.color(color)

    pen.penup()
    pen.goto(x, y)
    pen.setheading(0)

    pen.pendown()

    pen.circle(RING_RADIUS)

    pen.penup()

    screen.update()


# ============================================================
# DRAW OLYMPIC RINGS
# ============================================================

rings = [
    ("#0081C8", -155, 60),   # Blue
    ("#000000", 0, 60),       # Black
    ("#EE334E", 155, 60),     # Red
    ("#FCB131", -78, -15),    # Yellow
    ("#00A651", 78, -15),     # Green
]


for color, x, y in rings:
    draw_ring(color, x, y)


# ============================================================
# TITLE
# ============================================================

title = turtle.Turtle()

title.hideturtle()
title.penup()
title.color("#222222")

title.goto(0, -170)

title.write(
    "OLYMPIC RINGS",
    align="center",
    font=("Arial", 24, "bold")
)


# ============================================================
# SUBTITLE
# ============================================================

subtitle = turtle.Turtle()

subtitle.hideturtle()
subtitle.penup()
subtitle.color("#666666")

subtitle.goto(0, -205)

subtitle.write(
    "Python Turtle Graphics",
    align="center",
    font=("Arial", 14, "normal")
)


# ============================================================
# UPDATE SCREEN
# ============================================================

screen.update()


# ============================================================
# KEEP WINDOW OPEN
# ============================================================

screen.mainloop()