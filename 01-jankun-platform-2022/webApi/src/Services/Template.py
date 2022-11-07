import os
import requests
from Models.Template import Template as TemplateModel
from Models.Job import Job as JobModel
from Services.Job import Job

class Template:

    def __init__(self):
        self.global_template_path = "../../jankun/tests/template/"
        self.job_service = Job()

    def __create_file(self, full_path, folder, template):
        os.makedirs(folder, exist_ok=True)
        with open(full_path, "wb") as f:
            res = requests.get(template.templateFolderLink)
            f.write(res.content)

    def __check_if_template_exist(self, folder, template):
        full_path = f"{folder}/{template.name}.zip"
        if os.path.exists(full_path):
            raise Exception("Template already exists, 409")
        self.__create_file(full_path, folder, template)

    def create(self, data):
        template = None
        try:
            template = TemplateModel(**data)
        except:
            raise Exception("Invalid data, 400")
        job = self.job_service.get(uuid=template.job_uuid)
        if not job:
            raise Exception("Job not found, 400")
        job = job[0]
        job = JobModel(**job)
        template_folder = self.global_template_path + job.name
        self.__check_if_template_exist(template_folder, template)
        return "template created", 201
