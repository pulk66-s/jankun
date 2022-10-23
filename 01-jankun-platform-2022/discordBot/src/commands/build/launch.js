const { BuildApi } = require("../../services/API/BuildApi.js");

const buildLaunchCommand = async (args, from) => {
    const buildName = args[0].value;
    const file = args[1].attachment;
    const fileLink = file.attachment;
    const buildApi = new BuildApi();
    try {
        await buildApi.launchBuild(buildName, fileLink, from.id);
    } catch (error) {
        console.log(error);
        return "Build failed to launch, error: " + error.response.data;
    }
    return "Build launched successfully, you will receive an email when it is done";
}

module.exports = { buildLaunchCommand };
