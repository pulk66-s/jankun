const { BuildApi } = require("../../services/API/BuildApi.js");

const buildLaunchCommand = async (args, from) => {
    const job_uuid = args[0].value;
    const file = args[1].attachment;
    const fileLink = file.attachment;
    const buildApi = new BuildApi();
    try {
        await buildApi.launchBuild(job_uuid, fileLink, from.id);
    } catch (error) {
        return "Build failed to launch, error: " + error.response.data;
    }
    return "Build launched successfully, you will receive an email when it is done";
}

module.exports = { buildLaunchCommand };
