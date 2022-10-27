const { createJob } = require("./create.js");

const jobLaunchCommand = async (args, from) => {
    const subCommand = args[0];
    const subCommandName = subCommand.name;

    if (subCommandName === "create") {
        const res = await createJob(subCommand);
        return res;
    }
};

module.exports = { jobLaunchCommand };
