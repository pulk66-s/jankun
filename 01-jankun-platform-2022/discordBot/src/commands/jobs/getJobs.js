const { JobApi } = require('../../services/API/JobApi');

const getJobs = async (command) => {
    const jobApi = new JobApi();
    let datas = [];

    try {
        const uuid = command.options[0].value;
        datas = await jobApi.getJobs(uuid);
    } catch (err) {
        datas = await jobApi.getJobs();
    }
    res = "";
    for (let data of datas) {
        res += `Job ${data.uuid} : ${data.name} \n`;
    }
    if (res === "") {
        res = "No jobs found";
    }
    return res;
}

module.exports = { getJobs };
