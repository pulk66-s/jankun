from Utils.DB import DB
from Utils.Mail import Mail
from Models.Build import Build as BuildModel
from Models.User import User as UserModel
from Models.Job import Job as JobModel
from Services.Job import Job as JobService
from Services.User import User as UserService
import requests
import time
import os
import shutil

class Build:

    def __init__(self):
        self.db = DB()
        self.res_project_path = "../res/projects/"
        self.jenkins_url = "http://localhost:8080"
        self.jenkins_user = "admin"
        self.jenkins_token = "<JENKINS_TOKEN>"
        self.jenkins_project_name = "project.zip"
        self.jobService = JobService()
        self.userService = UserService()

    def __compress_test_file(self, project_folder):
        default_test_path = "../../jankun/testSrc/defaultProject"
        output_filename = "../../jankun/testSrc/defaultProject/res"
        res = shutil.make_archive(base_dir=".", root_dir=default_test_path, format='zip', base_name=output_filename)
        print(res)
        final_path = output_filename + ".zip"
        print(final_path)
        return final_path

    def __send_build_request(self, file_path, job, user):
        files = {
            "project.zip": open(file_path, "rb"),
            "tests.zip": open(self.__compress_test_file(job), "rb")
        }
        datas = {
            "binaryName": job.binary_name,
            "callback_url": "http://localhost:5000/api/builds/sendreport",
            "user_uuid": user.uuid
        }
        res = requests.post(
            url = f"{self.jenkins_url}/job/{job.name}/buildWithParameters",
            auth = (self.jenkins_user, self.jenkins_token),
            files = files,
            data = datas
        )
        print(res, res.text)
        return res.status_code == 201

    def __destroy_file(self, file_path):
        try:
            os.remove(file_path)
        except Exception as e:
            pass

    def __check_user_exist(self, build):
        user = None
        if build.discord_id:
            user = UserModel(discord_id=build.discord_id)
        if not user:
            raise Exception("Invalid request, 400")
        req = user.get_request()
        res = self.db.get(req)
        if not res:
            raise Exception("User not registered, 400")
        return UserModel(**res[0])

    def __format_content(self, content):
        res = content.replace("\n", "<br>")
        return res

    def launch_build(self, data):
        build = None
        try:
            build = BuildModel(**data)
        except Exception as e:
            print(e)
            raise Exception("Invalid build object, 400")
        user = self.__check_user_exist(build)
        timestamp = str(int(time.time()))
        project_folder = self.res_project_path + timestamp + build.job_uuid + ".zip"
        res = requests.get(build.projectFolderLink)
        with open(project_folder, "wb") as f:
            f.write(res.content)
        job = self.jobService.get(uuid=build.job_uuid)
        if job == []:
            raise Exception("Job not found, 404")
        job = JobModel(**job[0])
        self.jobService.copy_test_file(job)
        if not self.__send_build_request(project_folder, job, user):
            self.__destroy_file(project_folder)
            raise Exception("Error while sending build request, 500")
        self.__destroy_file(project_folder)
        return "Build launched", 200

    def send_report(self, uuid, file):
        user, _ = self.userService.get_user(uuid=uuid)
        if user == []:
            raise Exception("User not found, 404")
        print("user", user)
        user = UserModel(**user[0])
        file_content = file.read().decode("utf-8")
        print(file_content)
        Mail().send_build_result(
            email_to=user.email,
            build_result=self.__format_content(file_content)
        )
        return "OK"
