const { BaseApi } = require('./BaseApi');

class TemplateApi extends BaseApi {
    constructor() {
        super("http://localhost:5000/api/jobs/template");
    }
    
    async create(job, name, file) {
        return await this.post("/", {
            name: name,
            job_uuid: job,
            templateFolderLink: file
        });
    }
}

module.exports = { TemplateApi };