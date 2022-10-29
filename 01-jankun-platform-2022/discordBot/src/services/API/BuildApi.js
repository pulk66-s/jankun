const { BaseApi } = require("./BaseApi");

class BuildApi extends BaseApi {

    constructor() {
        super("http://localhost:5000/api/builds");
    }

    async launchBuild(job_uuid, fileLink, userId) {
        const response = await this.post("/", {
            job_uuid: job_uuid,
            projectFolderLink: fileLink,
            discord_id: userId
        });
        return response;
    }

}

module.exports = { BuildApi };