mod bin;
mod manifest;
mod suite;
mod test;
mod trace;

use std::env;

use manifest::Manifest;
use trace::Trace;

fn main() {
    let args: Vec<String> = env::args().collect();
    let manifest = args
        .get(1)
        .expect("Please provide the path to the manifest file as an argument");
    let mut trace = Trace::new("trace-pedago.txt");
    let mut manifest = Manifest::new(manifest);

    manifest.parse().expect("Failed to parse manifest file");

    let suite = manifest
        .generate_suite()
        .expect("Failed to generate test suite from manifest");
    let (_passed, failed, errors) = suite.run(&mut trace);
    
    trace.save("trace-pedago.txt")
        .expect("Failed to save trace file");
    
    if failed > 0 || errors > 0 {
        std::process::exit(1);
    }
}
