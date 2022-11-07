const jobCommandDescription = async () => {
    return {
        description: "Get a job",
        params: [
            "[create <name> <template> <binary_name> [bin]] - Create a job with the given name, template, and binary_name (the bin is optional)",
            "[gettests <job_uuid>] - Get all the tests of a job with the given job_uuid",
            "[addtest <name> <job> [input] [input_file] [output] [output_file]] - Add a test to a job with the given name, job, and input/output (the args are optional but in facts you must provides at least one input and one output)",
            "[get <job_uuid>] - Get a job with the given job_uuid",
        ],
    };
}

module.exports = { jobCommandDescription };