const { REST, Routes } = require("discord.js");

const TOKEN =
    "<DISCORD_BOT_TOKEN>";

const commands = [
    {
        name: "ping",
        description: "Replies with Pong!",
    },
    {
        name: "help",
        description: "Replies with a list of commands",
        options: [
            {
                name: "command",
                description: "The command you need help with",
                type: 3,
                required: false,
            }
        ]
    },
    {
        name: "tests",
        description: "all tests relative commands",
        type: 1,
        options: [
            {
                name: "get",
                description: "get a test",
                type: 1,
                options: [
                    {
                        name: "uuid",
                        description: "the uuid of the test",
                        type: 3,
                        required: true
                    }
                ]
            }
        ]
    },
    {
        name: "register",
        description: "Register a user to the database, so you can use the bot",
        options: [
            {
                name: "username",
                description: "The username you want to use",
                type: 3,
                required: true,
            },
            {
                name: "email",
                description: "The email you want to use",
                type: 3,
                required: true,
            },
        ],
    },
    {
        name: "build",
        description: "build a project and test it",
        options: [
            {
                name: "job_uuid",
                description: "The project you want to build",
                type: 3,
                required: true,
            },
            {
                name: "file",
                description: "The .zip that contains the project",
                type: 11,
                required: true,
            },
        ],
    },
    {
        name: "job",
        description: "All the commands related to jobs",
        type: 1,
        options: [
            {
                name: "create",
                description: "Create a job",
                type: 1,
                options: [
                    {
                        name: "name",
                        description: "The name of the job",
                        type: 3,
                        required: true,
                    },
                    {
                        name: "template",
                        description: "The template you want to use",
                        type: 3,
                        required: true,
                    },
                    {
                        name: "binary_name",
                        description: "The name of the binary",
                        type: 3,
                        required: true,
                    },
                    {
                        name: "bin",
                        description: "The bin you want to use",
                        type: 11,
                        required: false,
                    },
                ],
            },
            {
                name: "gettests",
                description: "Get all the tests of a job",
                type: 1,
                options: [
                    {
                        name: "job_uuid",
                        description: "The job you want to get the tests from",
                        type: 3,
                        required: true,
                    },
                ],
            },
            {
                name: "addtest",
                description: "Add a test to a job",
                type: 1,
                options: [
                    {
                        name: "name",
                        description: "The name of the test",
                        type: 3,
                        required: true,
                    },
                    {
                        name: "job",
                        description:
                            "The job you want to add the test to (uuid)",
                        type: 3,
                        required: true,
                    },
                    {
                        name: "input",
                        description: "The input of the test",
                        type: 3,
                        required: false,
                    },
                    {
                        name: "input_file",
                        description: "The input file of the test",
                        type: 11,
                        required: false,
                    },
                    {
                        name: "output_file",
                        description: "The output file of the test",
                        type: 11,
                        required: false,
                    },
                    {
                        name: "output",
                        description: "The output of the test",
                        type: 3,
                        required: false,
                    },
                ],
            },
            {
                name: "get",
                description: "Get a job",
                type: 1,
                options: [
                    {
                        name: "uuid",
                        description: "The job you want to get (uuid)",
                        type: 3,
                        required: false,
                    },
                ],
            },
        ],
    },
    {
        name: "template",
        description: "All the commands related to tests templates",
        type: 1,
        options: [
            {
                name: "create",
                description: "Create a template",
                type: 1,
                options: [
                    {
                        name: "job",
                        description:
                            "The job you want to create the template for",
                        type: 3,
                        required: true,
                    },
                    {
                        name: "name",
                        description: "The name of the template",
                        type: 3,
                        required: true,
                    },
                    {
                        name: "file",
                        description: "The .zip that contains the template",
                        type: 11,
                        required: true,
                    },
                ],
            },
        ],
    },
];

const initCmdDoc = async () => {
    const CLIENT_ID = "1033138148072489040";
    const rest = new REST({ version: "10" }).setToken(TOKEN);
    try {
        console.log("Started refreshing application (/) commands.");

        await rest.put(Routes.applicationCommands(CLIENT_ID), {
            body: commands,
        });

        console.log("Successfully reloaded application (/) commands.");
    } catch (error) {
        console.error(error);
    }
};

module.exports = { initCmdDoc, TOKEN };
