const { createJob } = require("./create.js");
const { addTest } = require("./addTest.js");
const { getJobs } = require("./getJobs.js");

const jobLaunchCommand = async (args, from) => {
    const subCommand = args[0];
    const subCommandName = subCommand.name;

    const funcs = {
        create: createJob,
        addtest: addTest,
        get: getJobs
    }
    try {
        return await funcs[subCommandName](subCommand);
    } catch (error) {
        console.log(error);
        return "Command failed";
    }
};

module.exports = { jobLaunchCommand };
