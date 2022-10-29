from Models.Job import Job as JobModel
from Utils.Jenkins import Jenkins
from Utils.DB import DB
import requests
import os
import shutil

class Job:
    
    def __init__(self):
        self.jenkins = Jenkins()
        self.db = DB()
        self.template_path = "../../jankun/xml/"
        self.bin_path = "../../jankun/bin/"
        self.test_path = "../../jankun/tests"
        self.test_src_path = "../../jankun/testSrc"

    def __download_bin(self, job):
        folder = self.bin_path + job.name
        full_path = folder + "/" + job.binary_name
        res = requests.get(job.binary_link)
        if not os.path.exists(folder):
            os.mkdir(folder)
        with open(full_path, "wb") as f:
            f.write(res.content)
        os.chmod(full_path, 0o777)

    def __create_test_lists(self, job):
        full_path = f"{self.test_path}/projects/{job.name}"
        with open(full_path, "w") as f:
            f.write("")

    def get_full_bin_path(self, job):
        return self.bin_path + job.name + "/" + job.binary_name

    def get_test_list_path(self, job):
        return f"{self.test_path}/projects/{job.name}"

    def have_bin(self, job):
        full_path = self.get_full_bin_path(job)
        return os.path.exists(full_path)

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
        print(job)
        req = None
        keys, _ = job.get_infos()
        for i in ["name", "template", "binary_name"]:
            if not i in keys:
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
        if job.binary_link is not None:
            self.__download_bin(job)
        self.__create_test_lists(job)
        return "Job created", 201

    def copy_test_file(self, job):
        file_from = f"{self.test_path}/projects/{job.name}"
        file_to = f"{self.test_src_path}/defaultProject/testLists.txt"
        shutil.copyfile(file_from, file_to)
