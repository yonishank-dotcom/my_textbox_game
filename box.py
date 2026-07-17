import tkinter as tk
root = tk.Tk
inputBox = tk.entry(root, width=30)
btn = tk.button(root, text="enter",command=enter_guess)
inputBox.grid(0,0)
btn.grid(1,0)
def enter_guess():
  guess = inputBox.get()
