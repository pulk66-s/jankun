const { initCmdDoc } = require("./config.js");
const { Client, GatewayIntentBits } = require("discord.js");
const client = new Client({ intents: [GatewayIntentBits.Guilds] });

const TOKEN = "<DISCORD_BOT_TOKEN>"

client.on("ready", () => {
    console.log(`Logged in as ${client.user.tag}!`);
});

initCmdDoc(TOKEN);

client.on("interactionCreate", async interaction => {
    if (!interaction.isChatInputCommand()) return;

    if (interaction.commandName === "ping") {
        await interaction.reply("Pong!");
    }
});

client.login(TOKEN);