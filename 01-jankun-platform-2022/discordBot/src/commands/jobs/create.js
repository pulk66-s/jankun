const { JobApi } = require("../../services/API/JobApi");

const createJob = async (command) => {
    const jobApi = new JobApi();
    const name = command.options[0].value;
    const template = command.options[1].value;
    const binaryName = command.options[2].value;
    try {
        const binAttachment = command.options[3].attachment;
        const binLink = binAttachment.attachment;
        await jobApi.createJob(name, template, binaryName, binLink);
    } catch (e) {
        await jobApi.createJob(name, template, binaryName);
    }
    return "Job created successfully";
};

module.exports = { createJob };