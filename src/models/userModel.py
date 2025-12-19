from db.extent import db
from datetime import datetime
from sqlalchemy import Enum
from src.utils.enums import UserType


class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    userName = db.Column(db.String(80), nullable=True)
    age = db.Column(db.Integer, nullable=True)
    email = db.Column(db.String(120), nullable=False)
    isRegistered = db.Column(db.Boolean, nullable=False, default=False)
    isLogin = db.Column(db.Boolean, nullable=False, default=False)
    firstName = db.Column(db.String(80), nullable=True)
    lastName = db.Column(db.String(80), nullable=True)
    password = db.Column(db.String(80), nullable=False)
    userType = db.Column(Enum(UserType), nullable=False, default=UserType.user)
    createdAt = db.Column(db.DateTime, default=datetime.now())
    updatedAt = db.Column(
        db.DateTime,
        default=datetime.now(),
        onupdate=datetime.now()
    )

    def __init__(self,email, password):
        self.email = email
        self.password = password

