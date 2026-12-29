# rowcheck

[![Tests](https://github.com/aymenyene/rowcheck/actions/workflows/tests.yml/badge.svg)](https://github.com/aymenyene/rowcheck/actions/workflows/tests.yml)

Catch spreadsheet export errors before importing CSV data. Runs locally with Python 3.10+ and the standard library. No installation or network connection is needed after download.

![rowcheck sample runs showing flagged and passing input](preview.svg)

## Quick start

[Download the source](https://github.com/aymenyene/rowcheck/archive/refs/heads/main.zip), extract it and open a terminal in the project folder. On Windows you can use `py` instead of `python`.

```sh
python rowcheck.py example.txt
python rowcheck.py clean.txt
```

The first command deliberately reports findings. The second shows what a passing check looks like. Replace the filename with the path to your own UTF-8 CSV file. The checker leaves your input unchanged.

## Worked example

Input from [example.txt](example.txt)

```text
id,ID,
1,2
```

Terminal output

```text
Duplicate header at column 2
Blank header at column 3
Record 2 has 2 fields, expected 3
3 finding(s)
```

Rename duplicate columns and check delimiters. Enclose cells containing commas or line breaks in double quotes. Compare the [passing example](clean.txt).

## Scope

Check comma-separated CSV files for blank or repeated column names and inconsistent record widths. Header comparisons ignore case and outer whitespace. Record numbers include the header.

## Automation

```sh
python rowcheck.py example.txt --json
```

On a valid invocation, standard output contains a JSON array of finding descriptions. Input errors go to standard error.

| Exit | Meaning |
| --- | --- |
| 0 | No findings |
| 1 | Review findings |
| 2 | Check arguments, input path or format |

## Help improve the checker

[Report a problem](https://github.com/aymenyene/rowcheck/issues/new) or read the [contribution guide](CONTRIBUTING.md). Use fictional inputs to protect private information.

[MIT license](LICENSE)
