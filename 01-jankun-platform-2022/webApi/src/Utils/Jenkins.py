import os
import jenkins
import dotenv

class Jenkins:
    
    def __init__(self):
        dotenv.load_dotenv("../../.env")
        self.server = jenkins.Jenkins(
            url=os.getenv("JENKINS_URL"),
            username=os.getenv("JENKINS_USERNAME"),
            password=os.getenv("JENKINS_PASSWORD")
        )

    def create_job(self, name, job_template) -> bool:
        try:
            with open(job_template, "r") as f:
                self.server.create_job(name, f.read())
            return True
        except:
            return False