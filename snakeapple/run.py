import random
import tkinter as tk

GRID_SIZE = 20
DIRECTIONS = ['Up', 'Left', 'Down', 'Right']
current_dir = "Right"
snake = [(100, 100), (80, 100), (60, 100)]
SPEED_MS = 400
HEIGHT = 400
WIDTH = 400
START = False
oval = None
snake_idle = True
score = 0

def set_apple():
    global oval
    canvas.delete("oval")
    oval_x = int(random.uniform(0, 400))
    oval_y = (int(random.uniform(0, 400)))

    for _, (x, y) in enumerate(snake):
        x_inter = abs(x-oval_x)
        y_inter = abs(y-oval_y)
        if x_inter<GRID_SIZE and y_inter<GRID_SIZE:
            print("apple skipped")
            set_apple()
            return

    oval = (oval_x, oval_y)
    color = "#FF0000"
    canvas.create_oval(oval_x, oval_y,  oval_x+ GRID_SIZE, oval_y + GRID_SIZE, fill=color, outline="black", tags="oval")

def draw_snake():
    global snake_idle
    canvas.delete("rectangle")
    for index, (x, y) in enumerate(snake):
        color = "#00FF00" if index == 0 else "#00AA00"
        canvas.create_rectangle(x, y, x + GRID_SIZE, y + GRID_SIZE, fill=color, outline="black", tags="rectangle")

    snake_idle=True

def is_new_direction_valid(new_dir):
    if new_dir in DIRECTIONS:
        current_index = DIRECTIONS.index(current_dir)
        if not new_dir == DIRECTIONS[current_index-2]:
            return True

def on_any_key(event):
    global snake, START, current_dir, snake_idle
    new_dir = event.keysym

    if not oval:
        set_apple()

    if not START:
        START= True
        update_game()

    if new_dir == "space":
        START= False if START else True

    if is_new_direction_valid(new_dir) and snake_idle:
        snake_idle = False
        current_dir = new_dir

def update_game():
    global root, canvas, SPEED_MS, score
    head_x, head_y = snake[0]
    if current_dir == 'Right':
        head_x+=GRID_SIZE
    elif current_dir == 'Left':
        head_x-=GRID_SIZE
    elif current_dir == 'Down':
        head_y+=GRID_SIZE
    elif current_dir == 'Up':
        head_y-=GRID_SIZE

    head_x %= WIDTH
    head_y %= HEIGHT

    if (head_x,head_y) in snake:
        print("*"*10,"Game Over","*"*10)
        print(f"Score: {score}")
        canvas.destroy()
        root.destroy()
        return

    snake.insert(0, (head_x, head_y))

    oval_x, oval_y = oval
    x_inter = abs(head_x-oval_x)
    y_inter = abs(head_y-oval_y)
    if not (x_inter<GRID_SIZE and y_inter<GRID_SIZE):
        snake.pop()
    else:
        score += 1.5*len(snake)
        set_apple()
        SPEED_MS = SPEED_MS-4 if SPEED_MS>=50 else 50

    draw_snake()

    if START:
        root.after(SPEED_MS, update_game)

root = tk.Tk()
root.title("Simple Python UI")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()

root.bind("<KeyPress>", on_any_key)

root.mainloop()
