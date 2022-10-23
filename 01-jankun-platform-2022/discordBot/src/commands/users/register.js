const { UserApi } = require("../../services/API/UserApi.js");

const registerCommand = async (args, from) => {
    const name = args[0].value;
    const email = args[1].value;
    const userApi = new UserApi();
    const fromId = from.id;

    try {
        await userApi.registerUser(name, email, fromId);
        return "User registered successfully";
    } catch (error) {
        return "User registration failed";
    }
}

module.exports = { registerCommand };