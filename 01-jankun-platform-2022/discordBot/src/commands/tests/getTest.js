const { EmbedBuilder } = require("discord.js");
const { TestApi } = require("../../services/API/TestApi.js");

const create_embedded_message = (test) => {
    const embed = new EmbedBuilder()
        .setColor(0x0099ff)
        .setTitle(`Tests description`)
        .setDescription(`Description of the test ${test.name}`)
        .addFields({
            name: "Input",
            value: test.str_input,
        })
        .addFields({
            name: "Output",
            value: test.str_output,
        })
        .setTimestamp();
    return {
        embeds: [embed],
    };
};

const getTestInfo = async (command) => {
    const testApi = new TestApi();
    const test_uuid = command.options[0].value;
    const test = await testApi.getTest(test_uuid);
    return create_embedded_message(test);
};

module.exports = { getTestInfo };
