const { BaseApi } = require("./BaseApi");

class UserApi extends BaseApi {

    constructor() {
        super("http://localhost:5000/api/users");
    }

    async registerUser(name, email, fromId) {
        const response = await this.post("/", {
            name: name,
            email: email,
            discord_id: fromId
        });
        return response;
    }
}

module.exports = { UserApi };