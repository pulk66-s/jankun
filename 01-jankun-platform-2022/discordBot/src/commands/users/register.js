const { UserApi } = require("../../services/API/UserApi.js");

const registerCommand = async (args) => {
    const name = args[0].value;
    const email = args[1].value;
    const userApi = new UserApi();

    try {
        await userApi.registerUser(name, email)
        return "User registered successfully";
    } catch (error) {
        console.error(error);
        return "User registration failed";
    }
}

module.exports = { registerCommand };