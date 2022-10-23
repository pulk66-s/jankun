const { BaseApi } = require("./BaseApi");

class BuildApi extends BaseApi {

    constructor() {
        super("http://localhost:5000/api/builds");
    }

    async launchBuild(buildName, fileLink, userId) {
        const response = await this.post("/", {
            projectName: buildName,
            projectFolderLink: fileLink,
            discord_id: userId
        });
        return response;
    }

}

module.exports = { BuildApi };