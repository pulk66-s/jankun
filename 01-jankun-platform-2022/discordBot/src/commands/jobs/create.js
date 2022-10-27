const { JobApi } = require("../../services/API/JobApi");

const createJob = async (command) => {
    const jobApi = new JobApi();
    const name = command.options[0].value;
    const template = command.options[1].value;

    try {
        await jobApi.createJob(name, template);
        return "Job created successfully";
    } catch (err) {
        return "Job creation failed, error: " + err.response.data;
    }
};

module.exports = { createJob };