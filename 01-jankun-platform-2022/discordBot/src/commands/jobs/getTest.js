const { EmbedBuilder } = require("discord.js");
const { TestApi } = require("../../services/API/TestApi.js");
const { JobApi } = require("../../services/API/JobApi.js");

const MAX_FIELD_SIZE = 1024; // char
const UUID_SIZE = 36 + 1; // 36 char + 1 new line
const MAX_PAGE_LINES = Math.floor(MAX_FIELD_SIZE / UUID_SIZE);

const getWantedPage = (arr, page) => {
    const xmin = (page - 1) * MAX_PAGE_LINES;
    const xmax = page * MAX_PAGE_LINES;
    const wantedPage = arr.slice(xmin, xmax);
    return wantedPage;
};

const createEmbeddedMessage = (datas, job, page = 1) => {
    const names = getWantedPage(
        datas.map((data) => data.name),
        page
    );
    const uuids = getWantedPage(
        datas.map((data) => data.uuid),
        page
    );

    const namesStr = names.join("\n");
    const uuidsStr = uuids.join("\n");
    const exampleEmbed = new EmbedBuilder()
        .setColor(0x0099ff)
        .setTitle(`Tests list`)
        .setDescription(`Tests list for project ${job.name}`)
        .addFields({
            name: "Test names",
            value: namesStr,
            inline: true,
        })
        .addFields({
            name: "Test uuids",
            value: uuidsStr,
            inline: true,
        })
        .setTimestamp();
    return {
        embeds: [exampleEmbed],
    };
};

const getTests = async (command) => {
    const testApi = new TestApi();
    const jobApi = new JobApi();
    const job_uuid = command.options[0].value;
    let tests = [];
    try {
        tests = await testApi.getTests(job_uuid);
    } catch (err) {
        return "Failed to get tests: " + err;
    }
    if (tests.length === 0) {
        return "No tests found";
    }
    let datas = [];
    tests.forEach((test) => {
        datas.push({
            name: test.name,
            uuid: test.uuid,
        });
    });
    const job = (await jobApi.getJobs(job_uuid))[0];
    console.log("job", job);
    return createEmbeddedMessage(datas, job);
};

module.exports = { getTests };
