const { JobApi } = require("../../services/API/JobApi");

const createJob = async (command) => {
    const jobApi = new JobApi();
    const name = command.options[0].value;
    const template = command.options[1].value;
    const binaryName = command.options[2].value;
    const binAttachment = command.options[3].attachment;
    const binLink = binAttachment.attachment;

    try {
        await jobApi.createJob(name, template, binaryName, binLink);
        return "Job created successfully";
    } catch (err) {
        return "Job creation failed, error: " + err.response.data;
    }
};

module.exports = { createJob };