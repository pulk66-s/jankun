from Utils.DB import DB
from Utils.Mail import Mail
from Models.Build import Build as BuildModel
from Models.User import User as UserModel
import requests
import time
import os

class Build:

    def __init__(self):
        self.db = DB()
        self.res_project_path = "../res/projects/"
        self.jenkins_url = "http://localhost:8080/job/Jankun/buildWithParameters"
        self.jenkins_user = "admin"
        self.jenkins_token = "<JENKINS_TOKEN>"
        self.jenkins_project_name = "project.zip"

    def __send_build_request(self, file_path):
        files = {
            "project.zip": open(file_path, "rb")
        }
        res = requests.post(
            self.jenkins_url,
            auth = (self.jenkins_user, self.jenkins_token),
            files = files
        )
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

    def launch_build(self, data):
        build = None
        try:
            build = BuildModel(**data)
        except Exception as e:
            print(e)
            raise Exception("Invalid build object, 400")
        user = self.__check_user_exist(build)
        timestamp = str(int(time.time()))
        project_folder = self.res_project_path + timestamp + build.projectName + ".zip"
        res = requests.get(build.projectFolderLink)
        with open(project_folder, "wb") as f:
            f.write(res.content)
        if not self.__send_build_request(project_folder):
            self.__destroy_file(project_folder)
            raise Exception("Error while sending build request, 500")
        self.__destroy_file(project_folder)
        Mail().send_build_result(
            email_to=user.email,
            build_result="Build success"
        )
        return "Build launched", 200
