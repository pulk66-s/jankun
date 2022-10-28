const { BaseApi } = require("./BaseApi");

class TestApi extends BaseApi {

    constructor() {
        super("http://localhost:5000/api/tests");
    }

    async createTest(name, input, output, job) {
        return await this.post("/", {
            name: name,
            str_input: input,
            str_output: output,
            job_uuid: job,
        })
    }

}

module.exports = { TestApi };