const { BaseApi } = require("./BaseApi");

class JobApi extends BaseApi {
    constructor() {
        super("http://localhost:5000/api/jobs");
    }

    async createJob(name, template) {
        const response = await this.post("/", {
            name: name,
            template: template
        });
        return response;
    }

}

module.exports = { JobApi };
