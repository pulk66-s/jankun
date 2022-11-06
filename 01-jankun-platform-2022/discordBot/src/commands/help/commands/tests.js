const testsCommandDescription = async () => {
    return {
        description: "All the commands related to tests",
        params: [
            "[get <uuid>] - Get a test",
        ],
    };
}

module.exports = { testsCommandDescription };