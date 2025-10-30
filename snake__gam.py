# import required modules
import turtle
import time
import random

delay = 0.1
score = 0
high_score = 0

# Creating a window screen
wn = turtle.Screen()
wn.title("Snake Game")
wn.bgpic("image.gif/Bamboo grove isolated with green background _ Premium Vector.gif")
# the width and height can be put as user's choice
wn.setup(width=600, height=600)
wn.tracer(0)
# Draw border
border = turtle.Turtle()
border.speed(0)
border.color("black")
border.penup()
border.goto(-290, 290)
border.pendown()
border.pensize(3)

for _ in range(4):
    border.forward(580)
    border.right(90)

border.hideturtle()




# head of the snake
head = turtle.Turtle()
head.shape("triangle")
head.color("white")

head.penup()
head.goto(0, 0)
head.direction = "Stop"




# food in the game
food = turtle.Turtle()
colors = random.choice(['red', 'green', 'blue'])
shapes = random.choice(['circle', 'circle', 'circle'])
food.speed(0)
food.shape(shapes)
food.color(colors)
food.penup()
food.goto(0, 100)

# pen to write score
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("black")
pen.penup()
pen.hideturtle()
pen.goto(0, 250)
pen.write("Score : 0  High Score : 0", align="center", font=("candara", 24, "bold"))

# assigning key directions
def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        head.setheading(90)
        head.sety(head.ycor() + 20)
    if head.direction == "down":
        head.setheading(270)
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setheading(180)
        head.setx(head.xcor() - 20)
    if head.direction == "right":
        head.setheading(0)
        head.setx(head.xcor() + 20)



# keyboard bindings
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")
wn.onkeypress(lambda: wn.bye(), "Escape")  # press ESC to exit

segments = []

# Main Gameplay Loop
while True:
    wn.update()

    # Check for collision with border
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        time.sleep(1)
        head.goto(0, 0)
        head.direction = "Stop"

        # hide segments
        for segment in segments:
            segment.goto(1000, 1000)
        segments.clear()

        score = 0
        delay = 0.1

        pen.clear()
        pen.write(f"Score : {score}  High Score : {high_score}", align="center", font=("candara", 24, "bold"))

    # Check for collision with food
    if head.distance(food) < 20:
        x = random.randint(-270, 270)
        y = random.randint(-270, 270)
        food.goto(x, y)

        # Add a segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("orange")
        new_segment.penup()
        segments.append(new_segment)

        delay -= 0.001
        score += 10

        if score > high_score:
            high_score = score

        pen.clear()
        pen.write(f"Score : {score}  High Score : {high_score}", align="center", font=("candara", 24, "bold"))

    # Move the end segments first in reverse order
    for index in range(len(segments)-1, 0, -1):
        x = segments[index-1].xcor()
        y = segments[index-1].ycor()
        segments[index].goto(x, y)

    # Move segment 0 to head
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

    # Check for head collision with body
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "Stop"

            for segment in segments:
                segment.goto(1000, 1000)
            segments.clear()

            score = 0
            delay = 0.1

            pen.clear()
            pen.write(f"Score : {score}  High Score : {high_score}", align="center", font=("candara", 24, "bold"))

    time.sleep(delay)

wn.mainloop()
