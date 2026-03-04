use crate::test::{Test, TestResult};
use crate::trace::Trace;

pub struct TestSuite {
    tests: Vec<Test>,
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

    pub fn run(&self, trace: &mut Trace) -> (usize, usize, usize) {
        let total = self.tests.len();
        let mut passed = 0;
        let mut failed = 0;
        let mut errors = 0;

        trace.log("");
        trace.log("========================================");
        trace.log(&format!("Running {} tests", total));
        trace.log("========================================");
        trace.log("");

        for test in &self.tests {
            match test.run(trace) {
                TestResult::Pass => passed += 1,
                TestResult::Fail(_) => failed += 1,
                TestResult::Error(_) => errors += 1,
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

        (passed, failed, errors)
    }
}
