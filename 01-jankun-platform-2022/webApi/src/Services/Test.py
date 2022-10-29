from Utils.DB import DB
from Models.Test import Test as TestModel
from Models.Job import Job as JobModel
from Services.Job import Job as JobService
from Utils.Jenkins import Jenkins

class Test:
    
    def __init__(self):
        self.db = DB()
        self.job_service = JobService()
        self.jenkins = Jenkins()

    def __test_test(self, job, test):
        bin_path = self.job_service.get_full_bin_path(job)
        self.jenkins.launch_test_default_binary_job(test.str_input, test.str_output, bin_path, test.uuid)

    def create(self, data):
        test = TestModel(**data)
        keys, _ = test.get_infos()
        for i in ["job_uuid", "name", "str_input", "str_output"]:
            if i not in keys:
                raise Exception("Missing field: " + i)
        req = test.create_request()
        job = self.job_service.get(uuid=test.job_uuid)
        if job == []:
            raise Exception("Job not found, 400")
        job = JobModel(**job[0])
        if not self.job_service.have_bin(job):
            raise Exception("this job has no default binary, 400")
        if not self.db.post(req):
            raise Exception("Failed to create test, 400")
        req = test.get_request()
        res = self.db.get(req)
        test = TestModel(**res[0])
        self.__test_test(job, test)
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

    def get(self, uuid=None, valid=True, test=None):
        req = None
        if test is not None:
            req = test.get_request()
        elif uuid is not None:
            req = TestModel(uuid=uuid, valid=valid).get_request()
        else:
            req = TestModel(valid=valid).get_request()
        return self.db.get(req)

    def turn_valid(self, uuid):
        test = TestModel(uuid=uuid, valid=False)
        if self.get(test=test) == []:
            raise Exception("Test not found, 400")
        new_test = TestModel(uuid=test.uuid, valid=True)
        req = test.update_request(new_test)
        if not self.db.post(req):
            raise Exception("Failed to update test, 400")
        test = TestModel(**self.get(test=new_test)[0])
        print(test)
        i = test.str_input
        o = test.str_output
        job = self.job_service.get(uuid=test.job_uuid)
        if job == []:
            raise Exception("Job not found, 400")
        job = JobModel(**job[0])
        path = self.job_service.get_test_list_path(job)
        with open(path, "a") as f:
            f.write(f"{i}<<>>{o}\n")
        return "Test validated", 200
