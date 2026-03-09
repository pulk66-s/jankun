use std::fs;

pub struct Trace {
    logs: Vec<String>,
}

impl Trace {
    pub fn new(_path: &str) -> Self {
        Trace {
            logs: Vec::new(),
        }
    }

    pub fn log(&mut self, log: &str) {
        self.logs.push(log.to_string());
        println!("{}", log);
    }

    pub fn save(&mut self, path: &str) -> Result<(), String> {
        fs::write(path, self.logs.join("\n")).map_err(|e| {
            eprintln!("Error saving trace: {}", e);
            format!("Failed to save trace to {}: {}", path, e)
        })
    }
}
