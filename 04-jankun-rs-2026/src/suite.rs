use crate::test::{Test, TestResult};
use crate::trace::Trace;

pub struct TestSuite {
    tests: Vec<Test>,
}

pub struct TestSuiteRes {
    pub passed: usize,
    pub failed: usize,
    pub error: usize
}

impl TestSuiteRes {
    pub fn new(passed: usize, failed: usize, error: usize) -> Self {
        Self {
            passed, failed, error
        }
    }
}

impl TestSuite {
    pub fn new() -> Self {
        TestSuite { 
            tests: Vec::new(),
        }
    }

    pub fn add_test(&mut self, test: Test) {
        self.tests.push(test);
    }

    pub fn run(&self, trace: &mut Trace) -> Result<TestSuiteRes, String> {
        let total = self.tests.len();
        let mut passed = 0;
        let mut failed = 0;
        let mut errors = 0;
        let mut failures: Vec<(String, String)> = Vec::new();

        trace.log("");
        trace.log("========================================");
        trace.log(&format!("Running {} tests", total));
        trace.log("========================================");
        trace.log("");

        for test in &self.tests {
            match test.run(trace)? {
                TestResult::Pass => passed += 1,
                TestResult::Fail(reason) => {
                    failed += 1;
                    failures.push((test.get_name().to_string(), reason));
                }
                TestResult::Error(reason) => {
                    errors += 1;
                    failures.push((test.get_name().to_string(), reason));
                }
            }
            trace.log("");
        }

        trace.log("========================================");
        trace.log("Test Results:");
        trace.log(&format!("  Total:  {}", total));
        trace.log(&format!("  Passed: {}", passed));
        trace.log(&format!("  Failed: {}", failed));
        trace.log(&format!("  Errors: {}", errors));
        trace.log("========================================");

        if !failures.is_empty() {
            trace.log("");
            trace.log("Failed Tests:");
            for (name, reason) in failures {
                trace.log(&format!("  • {}", name));
                trace.log(&format!("    {}", reason));
            }
            trace.log("========================================");
        }

        Ok(TestSuiteRes::new(passed, failed, errors))
    }
}
