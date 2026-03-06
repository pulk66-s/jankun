use crate::bin::{Bin, CommandOutput};
use crate::trace::Trace;
use regex::Regex;

pub struct Test {
    name: String,
    bin: Bin,
    expected: Option<String>,
    expected_err: Option<String>,
    setup: Option<String>,
    clean: Option<String>,
    expect_status_code: Option<i32>,
}

pub enum TestResult {
    Pass,
    Fail(#[allow(dead_code)] String),
    Error(#[allow(dead_code)] String),
}

impl Test {
    pub fn new(
        name: String,
        mut bin: Bin,
        expected: Option<String>,
        expected_err: Option<String>,
        setup: Option<String>,
        clean: Option<String>,
        expect_status_code: Option<i32>,
    ) -> Self {
        // Parse environment variables from setup command
        if let Some(setup_cmd) = &setup {
            for export in Self::parse_exports(setup_cmd) {
                bin.set_env(export.0, export.1);
            }
        }
        
        Test {
            name,
            bin,
            expected,
            expected_err,
            setup,
            clean,
            expect_status_code,
        }
    }
    
    fn parse_exports(cmd: &str) -> Vec<(String, String)> {
        let mut exports = Vec::new();

        for part in cmd.split(';') {
            let trimmed = part.trim();

            if let Some(export_part) = trimmed.strip_prefix("export ") {
                if let Some((key, value)) = export_part.split_once('=') {
                    // Remove quotes if present
                    let clean_value = value.trim_matches('"').trim_matches('\'').to_string();
                    exports.push((key.to_string(), clean_value));
                }
            } else if !trimmed.contains(' ') && trimmed.contains('=') && !trimmed.starts_with("./") {
                if let Some((key, value)) = trimmed.split_once('=') {
                    let clean_value = value.trim_matches('"').trim_matches('\'').to_string();
                    exports.push((key.to_string(), clean_value));
                }
            }
        }
        
        exports
    }

    pub fn get_name(&self) -> &str {
        &self.name
    }

    fn exec_shell_cmd(&self, cmd: &str) -> Result<CommandOutput, String> {
        use std::process::Command;
        let output = Command::new("sh")
            .arg("-c")
            .arg(cmd)
            .output()
            .map_err(|e| format!("Failed to execute shell command '{}': {}", cmd, e))?;

        let stdout = String::from_utf8_lossy(&output.stdout).to_string();
        let stderr = String::from_utf8_lossy(&output.stderr).to_string();
        let status = output.status.code().unwrap_or(-1);

        Ok(CommandOutput {
            stdout,
            stderr,
            status,
        })
    }

    fn extract_command_substitution(
        &self,
        chars: &mut std::iter::Peekable<std::str::Chars>,
    ) -> Result<String, String> {
        chars.next(); // consume '('
        let mut cmd = String::new();
        let mut depth = 1;

        while let Some(c) = chars.next() {
            if c == '(' {
                depth += 1;
                cmd.push(c);
            } else if c == ')' {
                depth -= 1;
                if depth == 0 {
                    break;
                }
                cmd.push(c);
            } else {
                cmd.push(c);
            }
        }

        let bin = Bin::new(&cmd);
        let output = bin.execute()?;
        Ok(regex::escape(&output.stdout.trim_end_matches('\n')))
    }

    fn extract_variable_braces(
        &self,
        chars: &mut std::iter::Peekable<std::str::Chars>,
    ) -> Result<String, String> {
        chars.next(); // consume '{'
        let mut var_name = String::new();

        while let Some(c) = chars.next() {
            if c == '}' {
                break;
            }
            var_name.push(c);
        }

        let bin = Bin::new(&format!("printf '%s' \"${}\"", var_name));
        let output = bin.execute()?;
        Ok(regex::escape(&output.stdout))
    }

    fn extract_simple_variable(
        &self,
        chars: &mut std::iter::Peekable<std::str::Chars>,
    ) -> Result<String, String> {
        let mut var_name = String::new();

        while let Some(&c) = chars.peek() {
            if c.is_alphanumeric() || c == '_' {
                var_name.push(c);
                chars.next();
            } else {
                break;
            }
        }

        let bin = Bin::new(&format!("printf '%s' \"${}\"", var_name));
        let output = bin.execute()?;
        Ok(regex::escape(&output.stdout))
    }

    fn expand_shell_vars(&self, text: &str) -> Result<String, String> {
        if !text.contains('$') {
            return Ok(text.to_string());
        }

        let mut result = String::new();
        let mut chars = text.chars().peekable();

        while let Some(ch) = chars.next() {
            if ch == '$' {
                match chars.peek() {
                    Some('(') => {
                        result.push_str(&self.extract_command_substitution(&mut chars)?);
                    }
                    Some('{') => {
                        result.push_str(&self.extract_variable_braces(&mut chars)?);
                    }
                    Some(c) if c.is_alphanumeric() || *c == '_' => {
                        result.push_str(&self.extract_simple_variable(&mut chars)?);
                    }
                    _ => {
                        result.push(ch);
                    }
                }
            } else {
                result.push(ch);
            }
        }

        Ok(result)
    }

    fn check_regex(
        &self,
        reg: &String,
        txt: String,
        trace: &mut Trace,
    ) -> Result<TestResult, String> {
        let expanded_reg = self.expand_shell_vars(reg)?;
        let regex = match Regex::new(&expanded_reg) {
            Ok(r) => r,
            Err(e) => {
                let err_msg = format!("Invalid regex pattern '{}': {}", expanded_reg, e);
                trace.log(&format!("  ❌ ERROR: {}", err_msg));
                return Ok(TestResult::Error(err_msg));
            }
        };

        if regex.is_match(&txt) {
            trace.log("  ✅ PASS");
            return Ok(TestResult::Pass);
        } else {
            let fail_msg = format!(
                "Output does not match expected pattern.\n  Expected: {}\n  Got: {}",
                expanded_reg,
                txt.trim()
            );
            trace.log(&format!("  ❌ FAIL: {}", fail_msg));
            return Ok(TestResult::Fail(fail_msg));
        }
    }

    fn check_expect(&self, txt: String, trace: &mut Trace) -> Result<TestResult, String> {
        if let Some(reg) = &self.expected {
            self.check_regex(reg, txt, trace)
        } else {
            Ok(TestResult::Pass)
        }
    }

    fn check_expect_err(&self, txt: String, trace: &mut Trace) -> Result<TestResult, String> {
        if let Some(reg) = &self.expected_err {
            self.check_regex(reg, txt, trace)
        } else {
            Ok(TestResult::Pass)
        }
    }

    fn check_status_code(&self, status: i32, trace: &mut Trace) -> Result<TestResult, String> {
        if let Some(expected_status) = self.expect_status_code {
            trace.log(&format!("  [STATUS]: {}", status));
            if status == expected_status {
                trace.log(&format!("  ✅ Status code matches (expected: {})", expected_status));
                Ok(TestResult::Pass)
            } else {
                let fail_msg = format!(
                    "Status code mismatch. Expected: {}, Got: {}",
                    expected_status, status
                );
                trace.log(&format!("  ❌ FAIL: {}", fail_msg));
                Ok(TestResult::Fail(fail_msg))
            }
        } else {
            Ok(TestResult::Pass)
        }
    }

    fn check_output(&self, o: CommandOutput, trace: &mut Trace) -> Result<TestResult, String> {
        let stdout = o.stdout.trim_end_matches('\n').to_string();
        let stderr = o.stderr.trim_end_matches('\n').to_string();
        let status = o.status;

        if !stdout.is_empty() {
            trace.log(&format!("  [STDOUT]: {}", stdout));
        }
        if !stderr.is_empty() {
            trace.log(&format!("  [STDERR]: {}", stderr));
        }

        let status_result = self.check_status_code(status, trace)?;

        match status_result {
            TestResult::Fail(_) | TestResult::Error(_) => return Ok(status_result),
            _ => {}
        }

        let stdout_result = self.check_expect(stdout, trace)?;
        match stdout_result {
            TestResult::Fail(_) | TestResult::Error(_) => return Ok(stdout_result),
            _ => {}
        }
        self.check_expect_err(stderr, trace)
    }

    pub fn run(&self, trace: &mut Trace) -> Result<TestResult, String> {
        if let Some(c) = &self.setup {
            trace.log(&format!("  [SETUP]: Running setup command: {}", c));
            let setup_result = self.exec_shell_cmd(&c)?;
            if !setup_result.stderr.is_empty() {
                trace.log(&format!("  [SETUP STDERR]: {}", setup_result.stderr.trim()));
            }
            if !setup_result.stdout.is_empty() {
                trace.log(&format!("  [SETUP STDOUT]: {}", setup_result.stdout.trim()));
            }
        }

        let expected_display = self.expected.as_deref().unwrap_or("<none>");

        trace.log(&format!(
            "Running test '{}' with command '{}' expecting '{}'",
            self.name,
            self.bin.get_cmd(),
            expected_display
        ));

        let res = match self.bin.execute() {
            Ok(o) => self.check_output(o, trace),
            Err(e) => Ok(TestResult::Error(e)),
        };

        if let Some(c) = &self.clean {
            trace.log(&format!("  [CLEAN]: Running cleanup command: {}", c));
            let clean_result = self.exec_shell_cmd(&c)?;
            if !clean_result.stderr.is_empty() {
                trace.log(&format!("  [CLEAN STDERR]: {}", clean_result.stderr.trim()));
            }
        }
        res
    }
}
