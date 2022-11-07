const registerCommandDescription = async () => {
    return {
        description: "Register a user to the bot",
        params: [
            "<username> - The username of the user to register",
            "<email> - The email of the user to register",
        ],
    };
}

module.exports = { registerCommandDescription };