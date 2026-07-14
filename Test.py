import tkinter as tk
import time


class DigitalClock(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Digital Clock")
        self.configure(bg="SteelBlue")
        self.geometry("400x150")
        self.resizable(False, False)

        self.welcome_label = tk.Label(
            self,
            text="welcome to first git hub demo",
            font=("Segoe UI", 12),
            fg="black",
            bg="SteelBlue"
        )
        self.welcome_label.pack()

        self.time_label = tk.Label(
            self,
            font=("Segoe UI", 48, "bold"),
            fg="white",
            bg="SteelBlue"
        )
        self.time_label.pack(expand=True)

        self.update_clock()

    def update_clock(self):
        current_time = time.strftime("%H:%M:%S")
        self.time_label.config(text=current_time)
        self.after(1000, self.update_clock)


if __name__ == "__main__":
    clock = DigitalClock()
    clock.mainloop()
