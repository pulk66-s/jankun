const { EmbedBuilder } = require("discord.js");

const createEmbed = async (tests) => {
    const testList = tests.join("\n");
    return new EmbedBuilder()
        .setColor(0x0099ff)
        .setTitle("Command list")
        .setDescription("This is a list of all the commands in the bot")
        .addFields({
            name: "Commands",
            value: testList,
        })
        .setTimestamp();
};

const allCommandList = async (command) => {
    const commandList = ["ping", "help", "tests", "register", "build", "job"];
    return {
        embeds: [await createEmbed(commandList)]
    };
};

module.exports = { allCommandList };
