import random
import time
import turtle

game_window = turtle.Screen()
game_window.bgcolor("azure")
game_window.setup(width=800, height=600)
game_window.title("CatchTheTurtle")

width=400
height=300


t = turtle.Turtle()
t.shape("turtle")
t.color("green")
t.penup()
t.goto(0,0)
t.turtlesize(2)


hud = turtle.Turtle()
hud.hideturtle()  # HUD kendisi görünmesin, sadece yazı gözüksün
hud.penup()
hud.goto(0, 300)    # ekranın üst kısmı
hud.color("black")

score = 0

def update_hud():
    hud.clear()
    hud.write(f"Score: {score}", align="center", font=("Arial", 20, "bold"))

def on_turtle_click(x, y):
    global score
    score += 1
    update_hud()


counter = turtle.Turtle()
counter.hideturtle()
counter.penup()
counter.goto(0,260)
counter.color("black")

def update_timer (time_left):
    counter.clear()
    if time_left > 0:
        counter.write(f"Time Left: {time_left}sn", align="center", font=("Arial", 20, "bold"))
    else:
        counter.write("Time Is Up!!", align="center", font=("Arial", 20, "bold"))


start_time = time.time()
duration = 30

t.onclick(on_turtle_click)

update_hud()


while True:
    elapsed = time.time() - start_time
    time_left = int(duration - elapsed)

    if time_left >= 0:
        update_timer(time_left)

        x = random.randint(-width, width)
        y = random.randint(-height, height)

        t.goto(x,y)
        time.sleep(0.3)
    else:
        update_timer(0)
        break





turtle.done()

