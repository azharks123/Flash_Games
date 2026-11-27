import tkinter as tk

# Grid and window settings
GRID_SIZE = 20
WIDTH = 400
HEIGHT = 400
SPEED_MS = 120  # Lower = faster

class SnakeDemo:
    def __init__(self, root):
        self.root = root
        self.root.title("Tkinter Snake Drawing")
        
        # 1. Create the Canvas for drawing shapes
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()

        # 2. Define snake segments as (x, y) top-left coordinates
        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = "Right"

        # 3. Bind Arrow keys to change direction
        root.bind("<Up>", lambda e: self.change_dir("Up"))
        root.bind("<Down>", lambda e: self.change_dir("Down"))
        root.bind("<Left>", lambda e: self.change_dir("Left"))
        root.bind("<Right>", lambda e: self.change_dir("Right"))

        # 4. Start the drawing and movement loop
        self.update_game()

    def change_dir(self, new_dir):
        # Prevent reversing directly into itself
        opposites = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
        if new_dir != opposites.get(self.direction):
            self.direction = new_dir

    def draw_snake(self):
        self.canvas.delete("all")  # Clear previous frame
        
        for index, (x, y) in enumerate(self.snake):
            # Make the head brighter green than the body
            color = "#00FF00" if index == 0 else "#00AA00"
            
            # Draw a single box: create_rectangle(x1, y1, x2, y2)
            self.canvas.create_rectangle(
                x, y, x + GRID_SIZE, y + GRID_SIZE,
                fill=color, outline="black"
            )

    def update_game(self):
        head_x, head_y = self.snake[0]

        # Calculate new head position
        if self.direction == "Up":
            head_y -= GRID_SIZE
        elif self.direction == "Down":
            head_y += GRID_SIZE
        elif self.direction == "Left":
            head_x -= GRID_SIZE
        elif self.direction == "Right":
            head_x += GRID_SIZE

        # Wrap around screen edges
        head_x %= WIDTH
        head_y %= HEIGHT

        # Insert new head and remove the tail segment
        self.snake.insert(0, (head_x, head_y))
        self.snake.pop()

        self.draw_snake()
        
        # Schedule the next frame
        self.root.after(SPEED_MS, self.update_game)

root = tk.Tk()
game = SnakeDemo(root)
root.mainloop()
