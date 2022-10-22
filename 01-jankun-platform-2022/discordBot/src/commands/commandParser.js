const { registerCommand } = require("./users/register.js");

const parseCommand = async (interaction) => {
    const commandName = interaction.commandName;

    if (commandName === "ping") {
        interaction.reply("Pong!");
    } else if (commandName === "register") {
        interaction.reply(await registerCommand(interaction.options._hoistedOptions));
    }
}

module.exports = { parseCommand };