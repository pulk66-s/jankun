const { createJob } = require("./create.js");
const { addTest } = require("./addTest.js");
const { getJobs } = require("./getJobs.js");
const { getTests } = require("./getTest.js");

const jobLaunchCommand = async (args, from) => {
    const subCommand = args[0];
    const subCommandName = subCommand.name;

    const funcs = {
        create: createJob,
        addtest: addTest,
        gettests: getTests,
        get: getJobs,
    };
    try {
        return await funcs[subCommandName](subCommand);
    } catch (error) {
        console.log(error);
        return "Command failed: " + error.response.data;
    }
};

module.exports = { jobLaunchCommand };
