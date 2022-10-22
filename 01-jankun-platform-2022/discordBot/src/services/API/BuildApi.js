const { BaseApi } = require("./BaseApi");

class BuildApi extends BaseApi {

    constructor() {
        super("http://localhost:5000/api/builds");
    }

    async launchBuild(buildName, fileLink) {
        const response = await this.post("/", {
            projectName: buildName,
            projectFolderLink: fileLink
        });
        return response;
    }

}

module.exports = { BuildApi };