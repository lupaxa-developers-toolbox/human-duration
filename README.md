<p align="center">
  <a href="https://github.com/lupaxa-developers-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/developers-toolbox/readme-logo.png" alt="Developers Toolbox" />
  </a>
</p>

<h1 align="center">Human Duration</h1>

Format a duration in seconds as human-readable text such as
`1 hour, 1 minute and 1 second`. The library accepts an `int`, a
`float`, or a `datetime.timedelta`. The matching command-line tool
prints the same strings.

The PyPI name is `lupaxa-human-duration`. The import path is
`lupaxa.human_duration`. The console script is `human-duration`.
`lupaxa` is a namespace package — there is no `lupaxa/__init__.py`.

Public names: `human_duration`, `__version__`, `get_version()`.

## Install

```bash
pip install lupaxa-human-duration
```

Requires Python 3.11+. There are no runtime dependencies.

From a clone of this repository (editable install):

```bash
make init
make python-install-dev
```

## Library

```python
from datetime import timedelta

from lupaxa.human_duration import human_duration

human_duration(3661)
# 1 hour, 1 minute and 1 second

human_duration(3661, style="compact")
# 1 hour, 1 minute and 1 second

human_duration(3661, style="short")
# 1 h, 1 m & 1 s

human_duration(3661, style="full")
# 0 years, 0 days, 1 hour, 1 minute and 1 second

human_duration(1.5)
# 1.5 seconds

human_duration(timedelta(seconds=1.5))
# 1.5 seconds
```

`style` is `"compact"` (the default), `"short"`, or `"full"`. Compact
and short skip units whose value is zero, except when the whole
duration is zero. Full always prints every unit, including zeros.

Years are 365 days (`31_536_000` seconds). They keep counting past
999. There is no calendar-aware year and no leap-year adjustment.

Zero is valid and formats as a duration. Negative seconds, a negative
`timedelta`, `NaN`, and infinities raise `ValueError`. `bool` and any
other type raise `TypeError`. An unknown `style` raises `ValueError`.

> **Note:** `timedelta` is a library input. The CLI does not parse
> timedelta literals.

## CLI

```bash
human-duration 3661
human-duration --style short 3661
human-duration --style full 1.5
human-duration -- -1
```

The CLI accepts one positional number of seconds (`int` or `float`
text) and optional `--style`. It prints the formatted string to stdout
and a trailing newline. `--help` and `--version` work as usual.

On error, including a negative value such as `human-duration -- -1`,
the CLI writes the exception message to stderr and exits `1`. Success
exits `0`. Unparsable seconds text is also an error.

## Development

```bash
make init
make python-check
```

`make init` checks out the makefile skills. `make python-check` runs
Ruff, mypy, and pytest.

<a href="https://github.com/the-lupaxa-project">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
