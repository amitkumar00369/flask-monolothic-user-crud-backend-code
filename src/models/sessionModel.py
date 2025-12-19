from datetime import datetime
from email.policy import default

from db.extent import db


class SessionModel(db.Model):
    __tablename__ = "session"
    id = db.Column(db.Integer, primary_key=True)
    userId = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    accessToken = db.Column(db.String(256), nullable=False)
    refreshToken = db.Column(db.String(256), nullable=False)
    deviceId = db.Column(db.Integer, db.ForeignKey('device.id'), nullable=False)
    deviceToken = db.Column(db.String(256), nullable=False)
    deviceName = db.Column(db.String(128), nullable=False)
    createdAt = db.Column(db.DateTime,default=datetime.now(), nullable=False)
    updatedAt = db.Column(db.DateTime,default=datetime.now(), nullable=False)