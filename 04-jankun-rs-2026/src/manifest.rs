use crate::{bin::Bin, suite::TestSuite, test::Test};
use serde_json::Value;
use std::fs;

fn extract_str<'a>(t: &'a Value, n: &str) -> Option<&'a str> {
    t.get(n).and_then(|v| v.as_str())
}

fn extract_string(t: &Value, n: &str) -> Option<String> {
    extract_str(t, n).map(|s| s.to_string())
}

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

    fn extract_cmds(
        &self,
        test: &Value,
        test_name: &str,
        skill_key: &str,
    ) -> Result<String, String> {
        let cmd_field = match test.get("stdin") {
            Some(field) => field,
            None => return Ok(String::new()), // stdin is optional, return empty string
        };

        if let Some(single_cmd) = cmd_field.as_str() {
            Ok(single_cmd.to_string())
        } else if let Some(cmds_array) = cmd_field.as_array() {
            Ok(cmds_array
                .iter()
                .map(|c| {
                    c.as_str().ok_or_else(|| {
                        format!(
                            "Command in stdin array must be a string in test '{}' in skill '{}'",
                            test_name, skill_key
                        )
                    })
                })
                .collect::<Result<Vec<_>, _>>()?
                .join("\n"))
        } else {
            Err(format!(
                "Test '{}' in skill '{}' has 'stdin' field that is neither a string nor an array",
                test_name, skill_key
            ))
        }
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
                let name = extract_str(test_value, "name")
                    .ok_or(format!("Test in skill {} is missing a name", skill_key))?;
                let cmd = self.extract_cmds(test_value, name, skill_key)?;

                let expect_status_code = test_value
                    .get("expect_status_code")
                    .and_then(|v| v.as_i64())
                    .map(|v| v as i32);

                let setup = extract_string(test_value, "setup");
                
                suite.add_test(Test::new(
                    name.to_string(),
                    Bin::new(&cmd),
                    extract_string(test_value, "expected"),
                    extract_string(test_value, "expected_err"),
                    setup,
                    extract_string(test_value, "clean"),
                    expect_status_code,
                ));
            }
        }
        Ok(suite)
    }
}
