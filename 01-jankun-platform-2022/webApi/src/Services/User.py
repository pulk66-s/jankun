from Utils.DB import DB
from Models.User import User as UserModel

class User:

    def __init__(self):
        self.mandatory_fields = ["name", "email"]
        self.optional_fields = ["uuid"]
        self.db = DB()

    def create_user(self, user):
        try:
            user = UserModel(**user)
        except Exception as e:
            print(e)
            raise Exception("Invalid user object, 400")
        req = user.create_request()
        if not self.db.post(req):
            raise Exception("User already exists, 400")
        return "User created", 200

    def get_user(self, uuid=None, data=None):
        user = None
        if uuid is not None:
            req = UserModel(uuid=uuid).get_request()
        elif data is not None:
            req = UserModel(**data).get_request()
        user = self.db.get(req)
        if not user:
            raise Exception("User not found, 400")
        return user, 200
