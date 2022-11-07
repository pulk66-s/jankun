const { initCmdDoc, TOKEN } = require("./config.js");
const { Client, GatewayIntentBits } = require("discord.js");
const client = new Client({ intents: [GatewayIntentBits.Guilds] });
const { parseCommand } = require("./commands/commandParser.js");

client.on("ready", () => {
    console.log(`Logged in as ${client.user.tag}!`);
});

initCmdDoc();

client.on("interactionCreate", async (interaction) => {
    if (!interaction.isChatInputCommand()) return;

    await parseCommand(interaction);
});

client.login(TOKEN);
