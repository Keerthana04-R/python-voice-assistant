import tkinter as tk
import random

# ---------------- Window ----------------
root = tk.Tk()
root.title("Happy Birthday")
root.geometry("600x400")
root.resizable(False, False)

canvas = tk.Canvas(root, width=600, height=400, highlightthickness=0)
canvas.pack()

# ---------------- Background ----------------
canvas.create_rectangle(0, 0, 600, 400, fill="#f4a6b8", outline="")

# ---------------- Cake ----------------
canvas.create_rectangle(220, 250, 380, 300, fill="#5a3d3d", outline="")
canvas.create_rectangle(220, 235, 380, 255, fill="#fff1f1", outline="")

for x in range(235, 365, 40):
    canvas.create_oval(x, 255, x+18, 275, fill="#fff1f1", outline="")

# ---------------- Candle ----------------
canvas.create_rectangle(295, 190, 305, 235, fill="white", outline="")
flame = canvas.create_oval(292, 170, 308, 190, fill="yellow", outline="")

def flicker():
    dx = random.randint(-2, 2)
    dy = random.randint(-2, 2)
    canvas.move(flame, dx, dy)
    root.after(150, flicker)

# ---------------- Typing Text ----------------
text = "Happy Birthday my ❤️"
typed = ""
text_item = canvas.create_text(
    300, 330,
    text="",
    font=("Comic Sans MS", 24, "bold"),
    fill="#c2185b"
)

def type_text(i=0):
    global typed
    if i < len(text):
        typed = text[:i+1]
        canvas.itemconfig(text_item, text=typed)
        root.after(120, lambda: type_text(i+1))

# ---------------- Confetti ----------------
confetti = []
colors = ["#ffffff", "#ffb6c1", "#ffd1dc"]

for _ in range(30):
    x = random.randint(0, 600)
    y = random.randint(-400, 0)
    size = random.randint(6, 10)
    confetti.append(
        canvas.create_oval(
            x, y, x+size, y+size,
            fill=random.choice(colors),
            outline=""
        )
    )

def fall_confetti():
    for c in confetti:
        canvas.move(c, 0, 3)
        x1, y1, x2, y2 = canvas.coords(c)
        if y1 > 400:
            canvas.coords(
                c,
                random.randint(0, 600),
                -10,
                random.randint(0, 600) + 8,
                0
            )
    root.after(70, fall_confetti)

# ---------------- Start Animations ----------------
type_text()
fall_confetti()
flicker()

root.mainloop()