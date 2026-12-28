"""Runs one tests.py against one solution and prints the results as JSON.

Started as a separate process, so that a solution cannot affect other solutions.
"""
import contextlib
import importlib.util
import io
import json
import sys


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    sys.dont_write_bytecode = True
    results = {}
    with contextlib.redirect_stdout(io.StringIO()):
        tests = load(sys.argv[1], "problem_tests")
        for name in sorted(n for n in vars(tests) if n.startswith("test_")):
            try:
                getattr(tests, name)(load(sys.argv[2], "solution"))
                results[name] = ""
            except Exception as error:
                results[name] = f"{type(error).__name__}: {error}"
    print(json.dumps(results))


if __name__ == "__main__":
    main()
