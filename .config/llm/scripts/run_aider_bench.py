#!/usr/bin/env python3
"""Aider Local Model Benchmark Script.

Verifies that Aider can communicate with the local Lemonade server,
execute a code edit using diff format, and run an automated test check.
"""

import os
import sys
import tempfile
import subprocess
import argparse

SAMPLE_PYTHON_FILE = '''def add_numbers(a, b):
    # Intentional bug for testing
    return a - b
'''

SAMPLE_TEST_FILE = '''import unittest
from target import add_numbers

class TestAdd(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add_numbers(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
'''

def main():
    parser = argparse.ArgumentParser(description="Test Aider code editing against Lemonade")
    parser.add_argument("--model", default="openai/Qwen3-Coder-30B-A3B-Instruct-GGUF", help="Aider model string")
    args = parser.parse_args()

    print(f"=== Aider Editing Benchmark: {args.model} ===")
    with tempfile.TemporaryDirectory() as tmpdir:
        target_path = os.path.join(tmpdir, "target.py")
        test_path = os.path.join(tmpdir, "test_target.py")
        prompt_path = os.path.join(tmpdir, "prompt.txt")

        with open(target_path, "w", encoding="utf-8") as f:
            f.write(SAMPLE_PYTHON_FILE)
        with open(test_path, "w", encoding="utf-8") as f:
            f.write(SAMPLE_TEST_FILE)
        with open(prompt_path, "w", encoding="utf-8") as f:
            f.write("Fix the bug in target.py so that test_target.py passes.")

        cmd = [
            "aider",
            "--model", args.model,
            "--no-git",
            "--yes-always",
            "--message-file", prompt_path,
            "--test-cmd", f"python {test_path}",
            "--auto-test",
            target_path
        ]

        print(f"Running command: {' '.join(cmd)}")
        try:
            res = subprocess.run(cmd, cwd=tmpdir, capture_output=True, text=True, timeout=180)
            print("Return code:", res.returncode)
            with open(target_path, "r", encoding="utf-8") as f:
                print("Resulting target.py content:")
                print(f.read())
            
            # Run test directly to verify
            test_res = subprocess.run([sys.executable, test_path], cwd=tmpdir, capture_output=True, text=True)
            if test_res.returncode == 0:
                print("[SUCCESS] Test passed autonomously!")
            else:
                print("[FAILED] Test failed:", test_res.stderr)
        except Exception as e:
            print("Error executing aider benchmark:", e)

if __name__ == "__main__":
    main()
