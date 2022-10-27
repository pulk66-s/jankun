from Models.Job import Job as JobModel
from Utils.Jenkins import Jenkins

class Job:
    
    def __init__(self):
        self.jenkins = Jenkins()
        self.template_path = "../../jankun/xml/"

    def create(self, job):
        job = JobModel(**job)
        print("job", job)
        if not job.is_completed():
            raise Exception("Job is not completed, 400")
        if not self.jenkins.create_job(job.name, self.template_path + job.template):
            raise Exception("Job already exists, 400")
        return "Job created", 201
