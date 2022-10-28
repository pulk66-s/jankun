from Models.Job import Job as JobModel
from Utils.Jenkins import Jenkins
from Utils.DB import DB

class Job:
    
    def __init__(self):
        self.jenkins = Jenkins()
        self.db = DB()
        self.template_path = "../../jankun/xml/"

    def delete(self, name=None):
        req = None
        if name is not None:
            req = JobModel(name=name).delete_request(force=True)
        if req is None:
            raise Exception("Job not found, 404")
        self.db.post(req)

    def get(self, name=None, uuid=None):
        req = None
        if name is not None:
            req = JobModel(name=name).get_request()
        elif uuid is not None:
            req = JobModel(uuid=uuid).get_request()
        else:
            req = JobModel().get_request()
        return self.db.get(req)

    def create(self, job):
        job = JobModel(**job)
        req = None
        if not job.is_completed():
            raise Exception("Job is not completed, 400")
        templateName = self.template_path + job.template + ".xml"
        try:
            with open(templateName, "r") as f:
                pass
        except:
            raise Exception("Template not found, 404")
        res = self.get(name=job.name)
        if res != []:
            raise Exception("Job already exists, 409")
        req = job.create_request()
        if not self.db.post(req):
            raise Exception("Job not created, 500")
        if not self.jenkins.create_job(job.name, templateName):
            self.delete(name=job.name)
            raise Exception("Job already existing, 400")
        return "Job created", 201

    def create_template(self, data):
        pass