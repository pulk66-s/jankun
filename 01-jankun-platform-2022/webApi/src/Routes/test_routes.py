from flask import Blueprint, request
from Utils.Decorator.Json import json_response
from Services.Test import Test

BP = Blueprint("test", __name__, template_folder="templates")

test_service = Test()

@BP.route("/", methods=["POST", "GET"])
@json_response
def test_root_route():
    if request.method == "POST":
        return test_service.create(request.json)
    elif request.method == "GET":
        return test_service.get()

@BP.route("/<uuid>", methods=["GET", "DELETE"])
@json_response
def test_uuid_route(uuid):
    if request.method == "GET":
        return test_service.get(uuid)
    elif request.method == "DELETE":
        return test_service.delete(uuid)

@BP.route("/valid/<uuid>", methods=["GET"])
@json_response
def test_valid_uuid_route(uuid):
    return test_service.turn_valid(uuid)
