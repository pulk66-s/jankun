from Utils.DB import DB
from Models.Build import Build as BuildModel

class Build:
    
    def __init__(self):
        self.db = DB()

    def launch_build(self, data):
        build = None
        print(data, type(data))
        try:
            build = BuildModel(**data)
        except Exception as e:
            print(e)
            raise Exception("Invalid build object, 400")
        print(build.projectFolderLink)
        return "Build launched", 200
