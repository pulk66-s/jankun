const { registerCommand } = require("./users/register.js");
const { buildLaunchCommand } = require("./build/launch.js");
const { jobLaunchCommand } = require("./jobs/launch.js");
const { templateLaunchCommand } = require("./templates/launch.js");
const { testsLaunchCommand } = require("./tests/launch.js");
const { helpLaunchCommand } = require("./help/launch.js");

const pingCommand = async (args, from) => {
    return "Pong!";
};

const parseCommand = async (interaction) => {
    const commandName = interaction.commandName;

    const funcs = {
        ping: pingCommand,
        register: registerCommand,
        build: buildLaunchCommand,
        job: jobLaunchCommand,
        template: templateLaunchCommand,
        tests: testsLaunchCommand,
        help: helpLaunchCommand,
    };
    try {
        const res = await funcs[commandName](
            interaction.options.data,
            interaction.user
        );
        interaction.reply(res);
    } catch (error) {
        console.error(error);
        interaction.reply("Command failed");
    }
};

module.exports = { parseCommand };
