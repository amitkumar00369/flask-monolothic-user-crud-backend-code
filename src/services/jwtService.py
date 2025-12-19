import os

import jwt
from dotenv import load_dotenv



load_dotenv()

class jwtService:

    def __init__(self):
        self.secret = os.getenv("JWT_SECRET")
    def createJwtToken(self, payload):
        token = jwt.encode(payload, self.secret, algorithm='HS256')
    def decodeJwtToken(self, token):
        return jwt.decode(token, self.secret, algorithm=['HS256'])

JwtService = jwtService()

