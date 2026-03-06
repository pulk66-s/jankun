use std::collections::HashMap;
use std::io::Write;
use std::process::{Command, Stdio};

pub struct Bin {
    path: String,
    env_vars: HashMap<String, String>,
}

pub struct CommandOutput {
    pub stdout: String,
    pub stderr: String,
    pub status: i32,
}

impl Bin {
    pub fn new(path: &str) -> Self {
        Bin {
            path: path.to_string(),
            env_vars: HashMap::new(),
        }
    }

    pub fn get_cmd(&self) -> &str {
        &self.path
    }

    pub fn set_env(&mut self, key: String, value: String) {
        self.env_vars.insert(key, value);
    }

    pub fn execute(&self) -> Result<CommandOutput, String> {
        let mut cmd = Command::new("./mysh");
        cmd.stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::piped());
        
        // Apply environment variables
        for (key, value) in &self.env_vars {
            cmd.env(key, value);
        }
        
        let mut child = cmd.spawn()
            .map_err(|e| format!("Failed to spawn mysh: {}", e))?;

        if let Some(mut stdin) = child.stdin.take() {
            stdin
                .write_all(self.path.as_bytes())
                .map_err(|e| format!("Failed to write to stdin: {}", e))?;
        }

        let output = child
            .wait_with_output()
            .map_err(|e| format!("Failed to wait for mysh: {}", e))?;

        let stdout = String::from_utf8_lossy(&output.stdout).to_string();
        let stderr = String::from_utf8_lossy(&output.stderr).to_string();
        let status = output.status.code().unwrap_or(-1);

        Ok(CommandOutput { stdout, stderr, status })
    }
}
