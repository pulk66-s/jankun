const { EmbedBuilder } = require("discord.js");
const { allCommandList } = require("./commands/all.js");
const { pingCommandDescription } = require("./commands/ping.js");
const { helpCommandDescription } = require("./commands/help.js");
const { registerCommandDescription } = require("./commands/register.js");
const { buildCommandDescription } = require("./commands/build.js");
const { jobCommandDescription } = require("./commands/job.js");
const { templateCommandDescription } = require("./commands/template.js");
const { testsCommandDescription } = require("./commands/tests.js");

const findCommand = async (commandName) => {
    const messages = {
        ping: pingCommandDescription,
        help: helpCommandDescription,
        register: registerCommandDescription,
        build: buildCommandDescription,
        job: jobCommandDescription,
        template: templateCommandDescription,
        tests: testsCommandDescription,
    };
    return {
        name: commandName,
        ...await messages[commandName](),
    };
};

const createEmbed = (command) => {
    return new EmbedBuilder()
        .setColor(0x0099ff)
        .setTitle(`Help for ${command.name}`)
        .setDescription(command.description)
        .addFields({
            name: "Parameters",
            value: command.params.length > 0 ? command.params.join("\n") : "None",
        })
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
