"""The check scripts in `adlc/checks/` keep their own test files, which run as scripts.
This runs each of them, so one command covers the whole package."""
import os
import subprocess
import sys
import unittest

CHECKS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "checks")


class CheckScripts(unittest.TestCase):
    def test_every_test_file_beside_a_check_script_passes(self):
        files = sorted(n for n in os.listdir(CHECKS) if n.startswith("test_") and n.endswith(".py"))
        self.assertEqual(files, ["test_build_snapshot.py", "test_commercial_check.py", "test_guard_env.py",
                                 "test_references_check.py", "test_relink.py", "test_tells_check.py",
                                 "test_upstream_redact_check.py"])
        for name in files:
            r = subprocess.run([sys.executable, os.path.join(CHECKS, name)], capture_output=True, text=True,
                               stdin=subprocess.DEVNULL)
            self.assertEqual(r.returncode, 0, f"{name}\n{r.stdout[-800:]}\n{r.stderr[-800:]}")


if __name__ == "__main__":
    unittest.main()
