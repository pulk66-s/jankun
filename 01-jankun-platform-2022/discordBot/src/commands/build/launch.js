const { BuildApi } = require("../../services/API/BuildApi.js");

const buildLaunchCommand = async (args) => {
    const buildName = args[0].value;
    const file = args[1].attachment;
    const fileLink = file.attachment;
    const buildApi = new BuildApi();
    try {
        await buildApi.launchBuild(buildName, fileLink);
    } catch (error) {
        return "Build failed to launch";
    }
    return "Build launched successfully, you will receive an email when it is done";
}

module.exports = { buildLaunchCommand };
