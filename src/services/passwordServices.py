from hashlib import md5
import os

from dotenv import load_dotenv
load_dotenv()
from bcrypt import checkpw, gensalt,hashpw




class passwordService:

    def __init__(self):
        self.salt = gensalt()

    def hash_password(self, password):
        print("salt",password, self.salt)
        return hashpw(password.encode("utf-8"), self.salt)

    def check_password(self, password, hashed_password):
        return checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))

PasswordService = passwordService()

