const { TemplateApi } = require("../../services/API/TemplateApi");

const createTemplate = async (command) => {
    const templateJob = command.options[0].value;
    const templateName = command.options[1].value;
    const templateFile = command.options[2].attachment;
    const fileLink = templateFile.attachment;
    const templateApi = new TemplateApi();

    try {
        await templateApi.create(templateJob, templateName, fileLink);
        return "Template created successfully";
    } catch (err) {
        console.error(err);
        return "Template creation failed, error: " + err.response.data;
    }
}

module.exports = { createTemplate };
