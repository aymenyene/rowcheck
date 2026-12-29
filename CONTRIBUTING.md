# Contributing to rowcheck

## Report a bug

Search existing issues first. Include your OS, Python version, the exact command, a minimal fictional CSV sample, actual output and expected output. Remove personal data and secrets.

## Propose a change

1. Fork the repository and create a focused branch.
2. Reproduce the problem with a test in test_checks.py or test_cli.py.
3. Make the smallest useful change. Preserve the command line and JSON output where possible.
4. Run `python -m unittest discover -v` at the project root. Check both sample files manually if the visible output changes.
5. Open a pull request explaining the impact and link the relevant issue. Include before and after output for changes to findings.

The test workflow runs on Python 3.10 and 3.14. Keep the runtime free of external dependencies unless a proposed dependency has been discussed first.
