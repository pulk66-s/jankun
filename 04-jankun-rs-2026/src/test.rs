use crate::bin::{Bin, CommandOutput};
use crate::trace::Trace;
use regex::Regex;

pub struct Test {
    name: String,
    bin: Bin,
    expected: String,
    setup: Option<String>,
}

pub enum TestResult {
    Pass,
    Fail(#[allow(dead_code)] String),
    Error(#[allow(dead_code)] String),
}

impl Test {
    pub fn new(name: String, bin: Bin, expected: String, setup: Option<String>) -> Self {
        Test {
            name,
            bin,
            expected,
            setup,
        }
    }

    fn run_setup(&self, trace: &mut Trace) -> Result<(), String> {
        if let Some(cmd) = &self.setup {
            let bin = Bin::new(&cmd);

            bin.execute()?;
            Ok(())
        } else {
            Ok(())
        }
    }

    fn check_output(&self, o: CommandOutput, trace: &mut Trace) -> Result<TestResult, String> {
        if !o.stdout.is_empty() {
            trace.log(&format!("  [STDOUT]: {}", o.stdout.trim()));
        }
        if !o.stderr.is_empty() {
            trace.log(&format!("  [STDERR]: {}", o.stderr.trim()));
        }

        let regex = match Regex::new(&self.expected) {
            Ok(r) => r,
            Err(e) => {
                let err_msg = format!("Invalid regex pattern '{}': {}", self.expected, e);
                trace.log(&format!("  ❌ ERROR: {}", err_msg));
                return Ok(TestResult::Error(err_msg));
            }
        };

        if regex.is_match(&o.combined) {
            trace.log("  ✅ PASS");
            return Ok(TestResult::Pass);
        } else {
            let fail_msg = format!(
                "Output does not match expected pattern.\n  Expected: {}\n  Got: {}",
                self.expected,
                o.combined.trim()
            );
            trace.log(&format!("  ❌ FAIL: {}", fail_msg));
            return Ok(TestResult::Fail(fail_msg));
        }
    }

    pub fn run(&self, trace: &mut Trace) -> Result<TestResult, String> {
        self.run_setup(trace)?;
        trace.log(&format!(
            "Running test '{}' with command '{}' expecting '{}'",
            self.name,
            self.bin.get_cmd(),
            self.expected
        ));
        match self.bin.execute() {
            Ok(o) => self.check_output(o, trace),
            Err(e) => Ok(TestResult::Error(e)),
        }
    }
}
