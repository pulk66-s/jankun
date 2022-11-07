const templateCommandDescription = async () => {
    return {
        description: "All the commands related to tests templates",
        params: [
            "[create <job> <name> <file>] - Create a template with the given name for the given job and the given file",
        ],
    };
}

module.exports = { templateCommandDescription };