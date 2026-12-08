#!/usr/bin/env python3
"""Project test runner. Isolated-mode safe: python3 -I -S -B run_tests.py  (also with -O).
-I ignores PYTHONPATH and the current directory, so test files are discovered and loaded by explicit path."""
import sys, unittest, importlib.util, pathlib
ROOT=pathlib.Path(__file__).resolve().parent
suite=unittest.TestSuite()
for p in sorted(ROOT.rglob("test_*.py")):
    spec=importlib.util.spec_from_file_location(p.stem,p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    suite.addTests(unittest.defaultTestLoader.loadTestsFromModule(m))
res=unittest.TextTestRunner(verbosity=1).run(suite)
if res.testsRun==0: print("NO TESTS FOUND: failing closed"); sys.exit(1)
if res.skipped: print("SKIPPED TESTS: failing closed"); sys.exit(1)
sys.exit(0 if res.wasSuccessful() else 1)
