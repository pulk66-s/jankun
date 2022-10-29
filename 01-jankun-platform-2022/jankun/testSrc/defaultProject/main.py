#!/bin/python3
import os
import sys

def get_tests_content(path):
    tests = []
    with open(path, "r") as f:
        lines = f.read().split("\n%§%§%§")[1:]
        tests = [line.split("<<>>") for line in lines]
    print(tests)
    return tests

def check_args(args):
    if len(args) != 2:
        print("./tests <binaryName>")
        exit(1)
    if not os.path.isfile(args[1]):
        print("No binary found")
        exit(1)

def launch_tests(binary, tests):
    fails = []
    success = []
    for i, o in tests:
        res = os.popen("./" + binary + " " + i).read()
        data = {
            "test": i,
            "res": {},
        }
        if res == o:
            data["res"] = {
                "input": i,
                "output": o
            }
            success.append(data)
        else:
            data["res"] = {
                "input": i,
                "output": o,
                "result": res
            }
            fails.append(data)
    return (success, fails)

def write_log(log_file, success, fails):
    with open(log_file, "w") as f:
        f.write("====== TEST PASSED SUCCESSFULLY =====\n")
        for test in success:
            f.write("Test: " + test["test"] + "\n")
            f.write("Input: [" + test["res"]["input"] + "]\n")
            f.write("Excepted Output: [" + test["res"]["output"] + "]\n")
            f.write("\n")
        f.write("====== TEST FAILED =====\n")
        for test in fails:
            f.write("Test: " + test["test"] + "\n")
            f.write("Input: [" + test["res"]["input"] + "]\n")
            f.write("Excepted Output: [" + test["res"]["output"] + "]\n")
            f.write("Result: [" + test["res"]["result"] + "]\n")
            f.write("\n")
        total_success = len(success)
        total_fails = len(fails)
        percent = (total_success / (total_success + total_fails)) * 100
        f.write("===== SUMMARY =====\n")
        f.write("Total success: " + str(total_success) + "\n")
        f.write("Total fails: " + str(total_fails) + "\n")
        f.write("Percent: " + str(percent) + "%\n")

def main(args):
    check_args(args)
    file_test_path = "testsSrc/testLists.txt"
    tests = get_tests_content(file_test_path)
    bin_name = args[1]
    success, fails = launch_tests(bin_name, tests)
    log_file = "log.txt"
    write_log(log_file, success, fails)

if __name__ == "__main__":
    main(sys.argv)
