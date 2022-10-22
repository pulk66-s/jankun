from Utils.DB import DB
from Models.Build import Build as BuildModel
import requests
import time

class Build:

    def __init__(self):
        self.db = DB()
        self.res_project_path = "../res/projects/"

    def launch_build(self, data):
        build = None
        try:
            build = BuildModel(**data)
        except Exception as e:
            print(e)
            raise Exception("Invalid build object, 400")
        timestamp = str(int(time.time()))
        project_folder = self.res_project_path + timestamp + build.projectName + ".zip"
        res = requests.get(build.projectFolderLink)
        with open(project_folder, "wb") as f:
            f.write(res.content)
        return "Build launched", 200
