"""Run unit tests and write actual results to evaluation.csv."""
import csv
import unittest
import test_project


def flatten(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from flatten(item)
        else:
            yield item


def main():
    suite = unittest.defaultTestLoader.loadTestsFromModule(test_project)
    tests = list(flatten(suite))
    result = unittest.TestResult()
    suite.run(result)
    failures = {test.id(): err for test, err in result.failures}
    errors = {test.id(): err for test, err in result.errors}
    rows = []
    for test in tests:
        test_id = test.id()
        name = test_id.split(".")[-1]
        if test_id in failures:
            status, actual = "FAIL", failures[test_id].splitlines()[-1]
        elif test_id in errors:
            status, actual = "ERROR", errors[test_id].splitlines()[-1]
        else:
            status, actual = "PASS", "Test executed successfully"
        rows.append([name, name.replace("test_", "").replace("_", " ").title(), "Expected behavior verified", actual, status])

    with open("evaluation.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Test ID", "Test Case", "Expected Result", "Actual Result", "Status"])
        writer.writerows(rows)

    print(f"Ran {result.testsRun} tests: {len(result.failures)} failures, {len(result.errors)} errors.")
    print("Actual results written to evaluation.csv")
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
