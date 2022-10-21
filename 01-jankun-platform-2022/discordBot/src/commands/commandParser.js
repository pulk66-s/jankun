const parseCommand = (interaction) => {
    const commandName = interaction.commandName;

    if (commandName === "ping") {
        interaction.reply("Pong!");
    }
}

module.exports = { parseCommand };