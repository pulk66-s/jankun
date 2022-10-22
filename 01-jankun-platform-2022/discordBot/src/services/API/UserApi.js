const { BaseApi } = require('./BaseApi');

class UserApi extends BaseApi {

    constructor() {
        super('http://localhost:5000/api');
    }

    async registerUser(name, email) {
        const response = await this.post('/users', {
            name: name,
            email: email
        });
        return response;
    }
}

module.exports = { UserApi };