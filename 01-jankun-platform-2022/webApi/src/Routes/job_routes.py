from flask import Blueprint, request
from Utils.Decorator.Json import json_response
from Services.Job import Job

BP = Blueprint("job", __name__, template_folder="templates")

job_service = Job()

@BP.route("/", methods=["POST"])
@json_response
def job_root_route():
    if request.method == "POST":
        return job_service.create(request.json)
