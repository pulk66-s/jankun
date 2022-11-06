const pingCommandDescription = async () => {
    return {
        description: "This command is used to test if the bot is online",
        params: []
    };
};

module.exports = { pingCommandDescription };
