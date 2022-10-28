const { createJob } = require("./create.js");
const { addTest } = require("./addTest.js");

const jobLaunchCommand = async (args, from) => {
    const subCommand = args[0];
    const subCommandName = subCommand.name;

    const funcs = {
        create: createJob,
        addtest: addTest,
    }
    try {
        return await funcs[subCommandName](subCommand);
    } catch (error) {
        console.log(error);
        return "Command failed";
    }
};

module.exports = { jobLaunchCommand };
