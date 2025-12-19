from src.models.sessionModel import SessionModel
from db.extent import db
class sessionService:

    @staticmethod
    def createSession(data):
        session = SessionModel(**data)
        db.session.add(session)
        db.session.commit()
        return session





SessionService = sessionService()