const { TestApi } = require("../../services/API/TestApi");

const getVar = (command, name) => {
    try {
        return command.options.find((option) => option.name === name);
    } catch (err) {
        return undefined;
    }
};

const addTest = async (command) => {
    const testApi = new TestApi();
    const name = command.options[0].value;
    const job = command.options[1].value;

    if (getVar(command, "input") && getVar(command, "input_file")) {
        return "You can't have both an input and an input file";
    } else if (getVar(command, "output") && getVar(command, "output_file")) {
        return "You can't have both an output and an output file";
    }

    const haveInputFile = getVar(command, "input_file") !== undefined;
    const haveOutputFile = getVar(command, "output_file") !== undefined;
    let input = undefined;
    let input_file = undefined;
    let output = undefined;
    let output_file = undefined;

    try {
        if (haveInputFile) {
            input_file = getVar(command, "input_file").attachment.attachment;
            if (haveOutputFile) {
                output_file = getVar(command, "output_file").attachment.attachment;
            } else {
                output = getVar(command, "output").value;
            }
        } else {
            input = getVar(command, "input").value;
            if (haveOutputFile) {
                output_file = getVar(command, "output_file").attachment.attachment;
            } else {
                output = getVar(command, "output").value;
            }
        }
    } catch (err) {
        return "You must have an input and an output " + err;
    }
    console.log(input, input_file, output, output_file);
    return await testApi.createTest(
        name,
        job,
        input,
        input_file,
        output,
        output_file
    );
};

module.exports = { addTest };
