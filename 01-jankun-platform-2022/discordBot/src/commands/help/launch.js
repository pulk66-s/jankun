const { allCommandList } = require("./commands/all.js");

const findCommand = (commandName) => {};

const createEmbed = (command) => {};

const helpLaunchCommand = async (args, from) => {
    let commandName = undefined;
    try {
        commandName = args[0].value;
    } catch (err) {}
    if (commandName) {
        return createEmbed(findCommand(commandName));
    } else {
        return await allCommandList();
    }
};

module.exports = { helpLaunchCommand };
