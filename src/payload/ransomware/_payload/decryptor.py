from .._core.constants import *
from pathlib import Path

class Decryptor():
  def __init__(self):
    pass

  def decryptFiles(self):
    with open("encKey.key", "rb") as key:
      secretKey = key.read()

    for file in FILES:
      encryptedFile = str(file) + EXT

      with open(encryptedFile, "rb") as fileContents:
        contents = fileContents.read()

      decryptedContents = Fernet(secretKey).decrypt(contents)

      with open(file, "wb") as fileContents:
        fileContents.write(decryptedContents)
        Path(encryptedFile).unlink(missing_ok=True)