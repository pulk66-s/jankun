const { BaseApi } = require("./BaseApi");

class JobApi extends BaseApi {
    constructor() {
        super("http://localhost:5000/api/jobs");
    }

    async createJob(name, template, binaryName, binAttachment = null) {
        let data = {};
        if (binAttachment) {
            data = {
                name: name,
                template: template,
                binary_name: binaryName,
                binary_link: binAttachment,
            };
        } else {
            data = {
                name: name,
                template: template,
                binary_name: binaryName,
            };
        }
        const response = await this.post("/", data);
        return response;
    }

    async getJobs(uuid = null) {
        if (uuid) {
            return await this.get(`/${uuid}`);
        } else {
            return await this.get("/");
        }
    }

    async getJobTest(uuid) {
        return await this.get(`/${uuid}/tests`);
    }
}

module.exports = { JobApi };
