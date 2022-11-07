from flask import Blueprint, request
from Utils.Decorator.Json import json_response
from Services.Job import Job
from Services.Template import Template
from Services.Test import Test

BP = Blueprint("jobs", __name__, template_folder="templates")

job_service = Job()
template_service = Template()
test_service = Test()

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
        return job_service.get(uuid=uuid)
    elif request.method == "DELETE":
        return job_service.delete(uuid=uuid)

@BP.route("/<uuid>/tests")
@json_response
def job_uuid_tests_route(uuid):
    return test_service.get(job_uuid=uuid)

@BP.route("/template/", methods=["POST"])
@json_response
def job_template_route():
    return template_service.create(request.json)
