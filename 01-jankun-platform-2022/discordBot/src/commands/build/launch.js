const { BuildApi } = require("../../services/API/BuildApi.js");

const buildLaunchCommand = async (args) => {
    const buildName = args[0].value;
    const file = args[1].attachment;
    const fileLink = file.attachment;
    const buildApi = new BuildApi();
    const res = await buildApi.launchBuild(buildName, fileLink);

    console.log(res);
    return "Not implemented yet";
}

module.exports = { buildLaunchCommand };
