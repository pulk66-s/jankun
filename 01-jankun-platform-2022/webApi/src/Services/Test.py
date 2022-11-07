from Utils.DB import DB
from Models.Test import Test as TestModel
from Models.Job import Job as JobModel
from Services.Job import Job as JobService
from Utils.Jenkins import Jenkins
import requests

class Test:
    
    def __init__(self):
        self.db = DB()
        self.job_service = JobService()
        self.jenkins = Jenkins()
        self.max_name_len = 36

    def __test_test(self, job, test):
        bin_path = self.job_service.get_full_bin_path(job)
        print("str input")
        print(test.str_input)
        print("str output")
        print(test.str_output)
        self.jenkins.launch_test_default_binary_job(test.str_input, test.str_output, bin_path, test.uuid)

    def __read_input_file(self, test):
        url = test.str_input_file
        res = requests.get(url)
        test.str_input = res.text

    def __read_output_file(self, test):
        url = test.str_output_file
        res = requests.get(url)
        test.str_output = res.text

    def __check_name(self, name):
        if len(name) > self.max_name_len:
            raise Exception(f"Name too long (max: {self.max_name_len}), 400")

    def create(self, data):
        test = TestModel(**data)
        keys, _ = test.get_infos()
        for i in ["job_uuid", "name"]:
            if i not in keys:
                raise Exception("Missing field: " + i)
        self.__check_name(test.name)
        if "str_input" not in keys and "str_input_file" not in keys:
            raise Exception("Missing field: str_input or str_input_file")
        if "str_output" not in keys and "str_output_file" not in keys:
            raise Exception("Missing field: str_output or str_output_file")
        if "str_input_file" in keys:
            self.__read_input_file(test)
            test.str_input_file = None
        if "str_output_file" in keys:
            self.__read_output_file(test)
            test.str_output_file = None
        print(test)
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

    def get(self, uuid=None, valid=True, test=None, job_uuid=None):
        req = None
        if test is not None:
            req = test.get_request()
        elif job_uuid is not None:
            req = TestModel(job_uuid=job_uuid, valid=valid).get_request()
            print("req", req)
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
            f.write(f"\n%§%§%§{i}<<>>{o}")
        return "Test validated", 200
