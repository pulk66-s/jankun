const helpCommandDescription = async () => {
    return {
        name: "discord",
        description: "Get the link to the discord server",
        params: [
            "[command] - The command to get help for",
        ],
    };
}

module.exports = { helpCommandDescription };