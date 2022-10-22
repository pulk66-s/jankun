const buildLaunchCommand = async (args) => {
    const buildName = args[0].value;
    const file = args[1].attachment;
    const fileLink = file.attachment;

    console.log(fileLink);
    return "Not implemented yet";
}

module.exports = { buildLaunchCommand };
