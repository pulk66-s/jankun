const { BaseApi } = require("./BaseApi");
const { JobApi } = require("./JobApi");

class TestApi extends BaseApi {
    constructor() {
        super("http://localhost:5000/api/tests");
        this.jobApi = new JobApi();
    }

    async getTests(job_uuid = undefined) {
        if (job_uuid) {
            return await this.jobApi.getJobTest(job_uuid);
        }
        return await this.get("/");
    }

    async createTest(
        name,
        job,
        input = undefined,
        input_file = undefined,
        output = undefined,
        output_file = undefined
    ) {
        let data = {};
        if (input) {
            if (output) {
                data = {
                    name: name,
                    str_input: input,
                    str_output: output,
                    job_uuid: job,
                };
            } else {
                data = {
                    name: name,
                    str_input: input,
                    str_output_file: output_file,
                    job_uuid: job,
                };
            }
        } else {
            if (output) {
                data = {
                    name: name,
                    str_input_file: input_file,
                    str_output: output,
                    job_uuid: job,
                };
            } else {
                data = {
                    name: name,
                    str_input_file: input_file,
                    str_output_file: output_file,
                    job_uuid: job,
                };
            }
        }
        return await this.post("/", data);
    }
}

module.exports = { TestApi };
