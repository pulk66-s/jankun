const { TestApi } = require("../../services/API/TestApi");

const addTest = async (command) => {
    const testApi = new TestApi();
    const name = command.options[0].value;
    const input = command.options[1].value;
    const output = command.options[2].value;
    const job = command.options[3].value;
    try {
        const test = await testApi.createTest(name, input, output, job);
        return test;
    } catch (error) {
        console.log(error);
        return "Error when creating test: " + error;
    }
}

module.exports = { addTest }
