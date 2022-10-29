from flask import Blueprint, request
from Services.Build import Build
from Utils.Decorator.Json import json_response

BP = Blueprint("build", __name__, template_folder="templates")

buildService = Build()

@BP.route("/", methods=["POST"])
@json_response
def create_build():
    if request.method == "POST":
        return buildService.launch_build(request.json)

@BP.route("/sendreport/<uuid>", methods=["POST"])
@json_response
def build_send_report(uuid):
    if request.method == "POST":
        return buildService.send_report(uuid, request.files["log.txt"])
