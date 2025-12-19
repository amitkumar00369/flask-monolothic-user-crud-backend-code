from db.extent import db
from src.models.userModel import User


class userService:

    @staticmethod
    def createUser(data):
        print("data",data)
        user = User(email = data["email"], password = data["password"])
        db.session.add(user)
        db.session.commit()
        return user
    @staticmethod
    def getUser(user_id):
        user = User.query.get_or_404(id=user_id)
        return user


UserService = userService()
