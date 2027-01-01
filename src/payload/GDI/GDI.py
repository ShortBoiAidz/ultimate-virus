import tkinter as tk
import random

#NOTE - Throws error if run directly so I made a custom one to make you run main.py, which works.
if __name__ == "__main__":
  raise RuntimeError("Run main.py instead of this file.")

from ._core.constants import SIZE, TEXT, NAMES

class GDI():
  def __init__(self):
    self.root = tk.Tk()
    self.root.title("DO NOT CLICK THE BUTTON")
    self.root.geometry(SIZE)

  def _rgbtohex(self, r, g, b):
    return f'#{r:02x}{g:02x}{b:02x}'

  def _hydra(self, window):
    window.destroy()

    for _ in range(2):
      randomName = random.choice(NAMES)

      grandchild = tk.Toplevel(self.root)
      grandchild.title(randomName)
      grandchild.geometry(SIZE)
      grandchild.configure(bg=self._rgbtohex(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))

      grandchild.protocol("WM_DELETE_WINDOW", lambda w=grandchild: self._hydra(w))

  def _triggerPayload(self):
    global child

    randomText = random.choice(TEXT)
    randomName = random.choice(NAMES)

    print(f"{randomText}")
    child = tk.Toplevel(self.root)
    child.title(randomName)
    child.geometry(SIZE)
    child.configure(bg=self._rgbtohex(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
    child.protocol("WM_DELETE_WINDOW", lambda: self._hydra(child))

    self.root.after(10, self._triggerPayload)
    self.root.withdraw()

  def _createButtons(self):
    self.enablePayload_button = tk.Button(self.root, font=("Consolas", 16), relief="raised", cursor="hand2", text="Click to fuck up your screen", command=self._triggerPayload)
    self.enablePayload_button.pack(pady=125)

  def run(self):
    self._createButtons()
    self.root.mainloop()