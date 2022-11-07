from flask import Blueprint, request
from Services.User import User
from Utils.Decorator.Json import json_response
from Utils.Decorator.token import auth_token_gen

userService = User()

BP = Blueprint("users", __name__, template_folder="templates")

@BP.route("/", methods=["POST", "GET"])
@json_response
def create_user():
    if request.method == "POST":
        return userService.create_user(request.json)
    elif request.method == "GET":
        return userService.get_user()

@BP.route("/<uuid>", methods=["GET", "DELETE", "PUT"])
@json_response
def user_uuid_route(uuid):
    if request.method == "GET":
        return userService.get_user(uuid=uuid)
    elif request.method == "DELETE":
        return userService.delete_user(uuid=uuid)
    elif request.method == "PUT":
        return userService.update_user(request.json, uuid=uuid)