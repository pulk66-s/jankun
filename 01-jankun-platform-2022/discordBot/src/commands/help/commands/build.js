const buildCommandDescription = async () => {
    return {
        description: "Build a job",
        params: [
            "<job_uuid> - The job you want to build",
            "<file> the .zip file of the job",
        ],
    };
}

module.exports = { buildCommandDescription };