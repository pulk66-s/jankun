from flask import Blueprint, request
from Utils.Decorator.Json import json_response
from Services.Job import Job
from Services.Template import Template

BP = Blueprint("jobs", __name__, template_folder="templates")

job_service = Job()
template_service = Template()

@BP.route("/", methods=["POST", "GET"])
@json_response
def job_root_route():
    if request.method == "POST":
        return job_service.create(request.json)
    elif request.method == "GET":
        return job_service.get()

@BP.route("/<uuid>", methods=["GET", "DELETE"])
@json_response
def job_uuid_route(uuid):
    if request.method == "GET":
        return job_service.get(uuid)
    elif request.method == "DELETE":
        return job_service.delete(uuid)

@BP.route("/template/", methods=["POST"])
@json_response
def job_template_route():
    return template_service.create(request.json)
