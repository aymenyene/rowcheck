# rowcheck

Check comma-separated CSV files for blank or repeated column names and inconsistent record widths. Header comparisons ignore case and outer whitespace. Record numbers include the header.

## Try it locally

Requires Python 3.10 or newer. No downloads, accounts or third-party packages needed.
Run these commands inside the extracted project directory.

```sh
python rowcheck.py example.txt
python rowcheck.py example.txt --json
python -m unittest -v
```

The example deliberately triggers findings. Replace example.txt with a UTF-8 input file.
The tool reads the file without modifying it. Exit codes are 0 for clean input, 1 for findings and 2 for input errors.
Use the JSON flag to integrate with other tools.

## Contributing

Include a small fictional input, the expected finding and a regression test with a proposed fix.
Avoid including private data in issue reports.

MIT licensed. See LICENSE.
