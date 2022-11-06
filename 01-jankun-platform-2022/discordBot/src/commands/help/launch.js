const { EmbedBuilder } = require("discord.js");
const { allCommandList } = require("./commands/all.js");
const { pingCommandDescription } = require("./commands/ping.js");

const findCommand = async (commandName) => {
    const messages = {
        ping: pingCommandDescription,
    };
    return {
        name: commandName,
        description: await messages[commandName](),
    };
};

const createEmbed = (command) => {
    return new EmbedBuilder()
        .setColor("#0099ff")
        .setTitle(command.name)
        .setDescription(command.description)
        .setTimestamp();
};

const helpLaunchCommand = async (args, from) => {
    let commandName = undefined;
    try {
        commandName = args[0].value;
    } catch (err) {}
    if (commandName) {
        console.log(`Help command called for ${commandName}`);
        return {
            embeds: [createEmbed(await findCommand(commandName))],
        };
    } else {
        return await allCommandList();
    }
};

module.exports = { helpLaunchCommand };
