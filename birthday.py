import tkinter as tk
import random

# Window
root = tk.Tk()
root.title("Happy Birthday")
root.geometry("600x400")
root.resizable(False, False)

canvas = tk.Canvas(root, width=600, height=400, highlightthickness=0)
canvas.pack()

# Background (draw ONCE)
canvas.create_rectangle(0, 0, 600, 400, fill="#f7b2b7", outline="")

# Cake (draw ONCE)
canvas.create_rectangle(220, 240, 380, 290, fill="#6b4f4f", outline="")
canvas.create_rectangle(220, 230, 380, 250, fill="#f5f5f5", outline="")

for x in range(230, 370, 35):
    canvas.create_oval(x, 245, x+20, 270, fill="#f5f5f5", outline="")

# Candle
canvas.create_rectangle(295, 180, 305, 230, fill="white", outline="")
canvas.create_oval(292, 160, 308, 180, fill="yellow", outline="")

# Text (draw ONCE)
canvas.create_text(
    300, 330,
    text="Happy Birthday my ❤️",
    font=("Comic Sans MS", 24, "bold"),
    fill="#c2185b"
)

# Confetti
confetti = []
colors = ["#ffffff", "#ff69b4", "#ffd1dc"]

for _ in range(35):
    x = random.randint(0, 600)
    y = random.randint(-400, 0)
    size = random.randint(6, 10)
    confetti.append(
        canvas.create_oval(x, y, x+size, y+size,
                           fill=random.choice(colors),
                           outline="")
    )

def animate_confetti():
    for c in confetti:
        canvas.move(c, 0, 4)
        x1, y1, x2, y2 = canvas.coords(c)
        if y1 > 400:
            canvas.coords(
                c,
                random.randint(0, 600),
                -10,
                random.randint(0, 600) + 8,
                0
            )
    root.after(80, animate_confetti)  # smoother, no tearing

animate_confetti()
root.mainloop()