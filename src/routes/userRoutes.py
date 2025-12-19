
from flask import Blueprint

from src.view.userView import createUser

user_bp = Blueprint("user_bp", __name__)

user_bp.route("/create", methods=["POST"])(createUser)
