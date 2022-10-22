const { REST, Routes } = require('discord.js');

const TOKEN = "<DISCORD_BOT_TOKEN>"

const commands = [
    {
        name: 'ping',
        description: 'Replies with Pong!',
    },
    {
        name: "register",
        description: "Register a user to the database, so you can use the bot",
        options: [
            {
                name: "username",
                description: "The username you want to use",
                type: 3,
                required: true
            },
            {
                name: "email",
                description: "The email you want to use",
                type: 3,
                required: true
            }
        ]
    }
];

const initCmdDoc = async () => {
    const CLIENT_ID = "1033138148072489040"
    const rest = new REST({ version: '10' }).setToken(TOKEN);
    try {
        console.log('Started refreshing application (/) commands.');

        await rest.put(Routes.applicationCommands(CLIENT_ID), { body: commands });

        console.log('Successfully reloaded application (/) commands.');
    } catch (error) {
        console.error(error);
    }
}

module.exports = { initCmdDoc, TOKEN };