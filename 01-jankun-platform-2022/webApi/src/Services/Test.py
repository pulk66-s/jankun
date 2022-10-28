from Utils.DB import DB
from Models.Test import Test as TestModel

class Test:
    
    def __init__(self):
        self.db = DB()

    def create(self, data):
        print("data", data)
        test = TestModel(**data)
        req = test.create_request()
        if not self.db.post(req):
            raise Exception("Failed to create test, 400")
        return "Test created", 201

    def delete(self, uuid=None):
        req = None
        if uuid is not None:
            req = TestModel(uuid=uuid).delete_request()
        if req is None:
            raise Exception("Failed to delete test, 400")
        if not self.db.post(req):
            raise Exception("Failed to delete test, 400")
        return "Test deleted", 200

    def get(self, uuid=None):
        req = None
        if uuid is not None:
            req = TestModel(uuid=uuid).get_request()
        else:
            req = TestModel().get_request()
        return self.db.get(req)
