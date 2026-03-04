use crate::{bin::Bin, suite::TestSuite, test::Test};
use serde_json::Value;
use std::fs;

pub struct Manifest {
    path: String,
    json: Value,
}

impl Manifest {
    pub fn new(path: &str) -> Self {
        Manifest {
            path: path.to_string(),
            json: Value::Null,
        }
    }

    pub fn parse(&mut self) -> Result<(), String> {
        let res =
            fs::read(&self.path).map_err(|e| format!("Failed to read manifest file: {}", e))?;

        self.json = serde_json::from_slice(&res)
            .map_err(|e| format!("Failed to parse manifest file: {}", e))?;
        Ok(())
    }

    pub fn generate_suite(&self) -> Result<TestSuite, String> {
        let skills = self
            .json
            .get("skills")
            .ok_or("Manifest is missing skills key")?;
        let mut suite = TestSuite::new();

        let iter = skills
            .as_object()
            .ok_or("Skills should be an object")?
            .iter();

        for (skill_key, skill_value) in iter {
            let output = skill_value
                .get("output")
                .ok_or(format!("Skill {} is missing output array", skill_key))?;
            let tests = output
                .as_array()
                .ok_or(format!("Skill {} output should be an array", skill_key))?;

            for test_value in tests {
                let name = test_value
                    .get("name")
                    .and_then(|v| v.as_str())
                    .ok_or(format!("Test in skill {} is missing a name", skill_key))?;
                let cmd = test_value
                    .get("cmd")
                    .and_then(|v| v.as_str())
                    .ok_or(format!(
                        "Test {} in skill {} is missing a cmd",
                        name, skill_key
                    ))?;
                let expected =
                    test_value
                        .get("expected")
                        .and_then(|v| v.as_str())
                        .ok_or(format!(
                            "Test {} in skill {} is missing an expected output",
                            name, skill_key
                        ))?;
                let setup = test_value
                    .get("setup")
                    .and_then(|v| v.as_str())
                    .map(|s| s.to_string());
                let test = Test::new(name.to_string(), Bin::new(cmd), expected.to_string(), setup);

                suite.add_test(test);
            }
        }
        Ok(suite)
    }
}
