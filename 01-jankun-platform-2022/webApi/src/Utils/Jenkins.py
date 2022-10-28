import os
import jenkins
import dotenv
import requests

class Jenkins:
    
    def __init__(self):
        dotenv.load_dotenv("../../.env")
        self.server = jenkins.Jenkins(
            url=os.getenv("JENKINS_URL"),
            username=os.getenv("JENKINS_USERNAME"),
            password=os.getenv("JENKINS_PASSWORD")
        )
        self.jenkins_url = os.getenv("JENKINS_URL")

    def create_job(self, name, job_template) -> bool:
        try:
            with open(job_template, "r") as f:
                self.server.create_job(name, f.read())
            return True
        except:
            return False

    def launch_test_default_binary_job(self, str_input, str_output, bin_path, test_uuid):
        with open(bin_path, "rb") as f:
            params = {
                "input": str_input,
                "output": str_output,
                "test_uuid": test_uuid,
                "callback_url": "http://localhost:5000/api/tests/valid"
            }
            files = {
                "bin": f.read()
            }
            url = f"{self.jenkins_url}/job/testDefaultBinary/buildWithParameters"
            auth = (os.getenv("JENKINS_USERNAME"), os.getenv("JENKINS_ADMIN_TOKEN"))
            requests.post(
                url=url,
                params=params,
                files=files,
                auth=auth
            )
