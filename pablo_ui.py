import tkinter as tk
import math

class PabloOrb:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Pablo AI")

        self.root.geometry("240x240+200+200")
        self.root.configure(bg="black")
        self.root.attributes("-topmost", True)
        self.root.overrideredirect(True)

        self.canvas = tk.Canvas(self.root, width=240, height=240, bg="black", highlightthickness=0)
        self.canvas.pack()

        # ORB
        self.circle = self.canvas.create_oval(90, 90, 150, 150, fill="blue", outline="")

        # GLOW RINGS
        self.ring1 = self.canvas.create_oval(70, 70, 170, 170, outline="blue", width=2)
        self.ring2 = self.canvas.create_oval(60, 60, 180, 180, outline="blue", width=1)

        self.text = self.canvas.create_text(120, 200, text="IDLE", fill="white")

        self.state = "idle"
        self.t = 0

        # ---------------- DRAG FEATURE ----------------
        self.offset_x = 0
        self.offset_y = 0

        self.canvas.bind("<Button-1>", self.start_move)
        self.canvas.bind("<B1-Motion>", self.do_move)

        self.animate()

    # ---------------- STATE ----------------
    def set_state(self, state):
        self.state = state

    # ---------------- ANIMATION ----------------
    def animate(self):
        colors = {
            "idle": "#1e90ff",
            "listening": "#00ff7f",
            "thinking": "#ffa500",
            "speaking": "#8a2be2"
        }

        color = colors.get(self.state, "#1e90ff")

        self.t += 0.08
        pulse = (math.sin(self.t) + 1) / 2

        r1 = 70 - pulse * 5
        r2 = 60 - pulse * 10
        r3 = 170 + pulse * 5
        r4 = 180 + pulse * 10

        self.canvas.itemconfig(self.circle, fill=color)

        self.canvas.coords(self.ring1, r1, r1, r3, r3)
        self.canvas.coords(self.ring2, r2, r2, r4, r4)

        self.canvas.itemconfig(self.ring1, outline=color)
        self.canvas.itemconfig(self.ring2, outline=color)

        self.canvas.itemconfig(self.text, text=self.state.upper())

        self.root.after(30, self.animate)

    # ---------------- DRAG FUNCTIONS ----------------
    def start_move(self, event):
        self.offset_x = event.x
        self.offset_y = event.y

    def do_move(self, event):
        x = self.root.winfo_x() + event.x - self.offset_x
        y = self.root.winfo_y() + event.y - self.offset_y
        self.root.geometry(f"+{x}+{y}")

    def run(self):
        self.root.mainloop()


orb = PabloOrb()

def start_ui():
    orb.run()

def set_state(state):
    orb.set_state(state)