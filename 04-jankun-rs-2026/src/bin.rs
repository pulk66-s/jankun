use std::process::Command;

pub struct Bin {
    path: String,
}

pub struct CommandOutput {
    pub stdout: String,
    pub stderr: String,
    pub combined: String,
}

impl Bin {
    pub fn new(path: &str) -> Self {
        Bin {
            path: path.to_string(),
        }
    }

    pub fn get_cmd(&self) -> &str {
        &self.path
    }

    pub fn execute(&self) -> Result<CommandOutput, String> {
        if self.path.is_empty() {
            return Err("Empty command".to_string());
        }

        let output = Command::new("sh")
            .arg("-c")
            .arg(&self.path)
            .output()
            .map_err(|e| format!("Failed to execute command '{}': {}", self.path, e))?;

        let stdout = String::from_utf8_lossy(&output.stdout).to_string();
        let stderr = String::from_utf8_lossy(&output.stderr).to_string();
        let mut combined = stdout.clone();

        combined.push_str(&stderr);
        Ok(CommandOutput {
            stdout,
            stderr,
            combined,
        })
    }
}
