from flask import request, jsonify, Response
from src.schemas.usersSchema import UserSchema
from src.services.passwordServices import PasswordService

from src.services.userService import UserService

def createUser():
    data = request.get_json()
    # print(data)

    schema = UserSchema()
    userData = schema.load(data)
    # print(userData)
    if '.' not in userData['email']:
        return Response(

            {"message": "Invalid domain of email","status": 400,"error": userData['email']},400
        )
    name,domain = userData["email"].split(".")
    if '@' not  in name:
        return Response(

            {"message": "Invalid email","status": 400,"error": name},400
        )
    print("here",userData)
    userData['password'] = PasswordService.hash_password(userData['password'])
    print(userData)


    user = UserService.createUser(userData)

    return jsonify({
        "message": "User created successfully",
        "data": schema.dump(user)
    }), 201
