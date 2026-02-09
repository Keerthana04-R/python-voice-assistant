import tkinter as tk
import random
import math

# ---------------- Window ----------------
root = tk.Tk()
root.title("Happy Birthday")
root.geometry("600x400")
root.resizable(False, False)

canvas = tk.Canvas(root, width=600, height=400, highlightthickness=0)
canvas.pack()

# ---------------- Gradient Background ----------------
for i in range(400):
    r = 247 - i // 6
    g = 178 - i // 8
    b = 183 - i // 10
    color = f"#{r:02x}{g:02x}{b:02x}"
    canvas.create_line(0, i, 600, i, fill=color)

# ---------------- Cake ----------------
canvas.create_rectangle(215, 250, 385, 300, fill="#4e342e", outline="")
canvas.create_rectangle(215, 235, 385, 255, fill="#fff5f7", outline="")
for x in range(230, 370, 40):
    canvas.create_oval(x, 255, x+18, 275, fill="#fff5f7", outline="")

# ---------------- Candle ----------------
canvas.create_rectangle(295, 190, 305, 235, fill="#ffffff", outline="")
flame = canvas.create_oval(292, 165, 308, 190, fill="#ffcc00", outline="")

def flame_flicker():
    canvas.move(flame, random.randint(-1, 1), random.randint(-1, 1))
    root.after(120, flame_flicker)

# ---------------- Breathing Text ----------------
text_item = canvas.create_text(
    300, 330,
    text="Happy Birthday ",
    font=("Comic Sans MS", 24, "bold"),
    fill="#c2185b"
)

scale = 1
direction = 1

def breathe():
    global scale, direction
    scale += 0.01 * direction
    if scale > 1.08 or scale < 0.95:
        direction *= -1
    canvas.scale(text_item, 300, 330, 1.01 if direction > 0 else 0.99, 1.01 if direction > 0 else 0.99)
    root.after(120, breathe)

# ---------------- Sparkles ----------------
sparkles = []
for _ in range(40):
    x = random.randint(0, 600)
    y = random.randint(0, 400)
    sparkle = canvas.create_oval(x, y, x+4, y+4, fill="white", outline="")
    sparkles.append(sparkle)

def sparkle_move():
    for s in sparkles:
        canvas.move(s, 0, random.choice([-1, 1]))
        x1, y1, x2, y2 = canvas.coords(s)
        if y1 < 0:
            canvas.coords(s, random.randint(0, 600), 400, random.randint(0, 600)+4, 404)
        if y1 > 400:
            canvas.coords(s, random.randint(0, 600), 0, random.randint(0, 600)+4, 4)
    root.after(90, sparkle_move)

# ---------------- Start Animations ----------------
flame_flicker()
breathe()
sparkle_move()

root.mainloop()