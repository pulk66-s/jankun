const testsLaunchCommand = async (args, from) => {
    const subCommand = args[0];
    const subCommandName = subCommand.name;

    const funcs = {
    };
    try {
        return await funcs[subCommandName](subCommand);
    } catch (error) {
        console.error(error);
        return "Command failed";
    }
};

module.exports = { testsLaunchCommand };
