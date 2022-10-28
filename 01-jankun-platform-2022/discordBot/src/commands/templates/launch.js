const { createTemplate } = require("./create");

const templateLaunchCommand = async (args, from) => {
    console.log("args", args)
    const subCommand = args[0];
    const subCommandName = subCommand.name;

    const funcs = {
        "create": createTemplate,
    }
    try {
        return await funcs[subCommandName](subCommand);
    } catch (error) {
        console.error(error);
        return "Command failed";
    }
}

module.exports = { templateLaunchCommand };
