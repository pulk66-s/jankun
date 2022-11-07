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
        req = None
        if uuid is not None:
            req = UserModel(uuid=uuid).get_request()
        elif data is not None:
            req = UserModel(**data).get_request()
        else:
            req = UserModel().get_request(without_filter=True)
        if req is None:
            raise Exception("Invalid request, 400")
        user = self.db.get(req)
        if not user:
            raise Exception("User not found, 400")
        return user, 200

    def delete_user(self, uuid=None, data=None):
        req = None
        if uuid is not None:
            req = UserModel(uuid=uuid).delete_request()
        elif data is not None:
            req = UserModel(**data).delete_request()
        if req is None:
            raise Exception("Invalid request, 400")
        if not self.db.post(req):
            raise Exception("User not found, 400")
        return "User deleted", 200

    def update_user(self, data, uuid=None):
        req = None
        if uuid is not None:
            req = UserModel(uuid=uuid).update_request(UserModel(**data))
        if req is None:
            raise Exception("Invalid request, 400")
        if not self.db.post(req):
            raise Exception("User already exists, 400")
        return "User updated", 200