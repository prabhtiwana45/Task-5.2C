import tkinter as tk
import tkinter.font
try:
    from gpiozero import PWMLED
    real_hw = True
except Exception:
    # Mock PWMLED so code can run on non-Raspberry Pi systems
    class PWMLED:
        def __init__(self, pin):
            self.pin = pin
            self.value = 0.0

        def __setattr__(self, name, value):
            if name == "value":
                object.__setattr__(self, name, value)
                print(f"[MOCK] LED {self.pin} brightness -> {value:.2f}")
            else:
                object.__setattr__(self, name, value)
    real_hw = False

# --- Hardware setup (PWM-capable GPIO pins) ---
led_green  = PWMLED(18)  # First Green LED
led_green1 = PWMLED(14)  # Second Green LED
led_green2 = PWMLED(15)  # Third Green LED

# --- GUI setup ---
win = tk.Tk()
win.title("LED Brightness Control")
myFont = tkinter.font.Font(family="Helvetica", size=12, weight="bold")

# --- Functions to update LED brightness ---
def update_green(val):
    led_green.value = int(val) / 100

def update_green1(val):
    led_green1.value = int(val) / 100

def update_green2(val):
    led_green2.value = int(val) / 100

# --- Sliders for each LED ---
green_slider = tk.Scale(
    win, from_=0, to=100, orient="horizontal",
    label="Green LED Brightness", command=update_green, length=300
)
green_slider.grid(row=0, column=0, padx=20, pady=20)

green1_slider = tk.Scale(
    win, from_=0, to=100, orient="horizontal",
    label="Other Green LED Brightness", command=update_green1, length=300
)
green1_slider.grid(row=1, column=0, padx=20, pady=20)

green2_slider = tk.Scale(
    win, from_=0, to=100, orient="horizontal",
    label="Other Other Green LED Brightness", command=update_green2, length=300
)
green2_slider.grid(row=2, column=0, padx=20, pady=20)

# --- Exit button ---
exit_button = tk.Button(win, text="Exit", font=myFont, command=win.destroy)
exit_button.grid(row=3, column=0, pady=20)

# --- Start GUI ---
win.mainloop()
