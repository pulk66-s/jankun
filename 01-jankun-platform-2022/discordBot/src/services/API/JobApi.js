const { BaseApi } = require("./BaseApi");

class JobApi extends BaseApi {
    constructor() {
        super("http://localhost:5000/api/jobs");
    }

    async createJob(name, template, binaryName, binAttachment) {
        const response = await this.post("/", {
            name: name,
            template: template,
            binary_name: binaryName,
            binary_link: binAttachment
        });
        return response;
    }

}

module.exports = { JobApi };
