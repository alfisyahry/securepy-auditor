# SecurePy Auditor

**Audit Python code for real security risks.**

Python security auditor with AST checks, custom rules, and HTML reports.

## Why This Exists

Many teams need small, local tools that solve practical data and security workflows without a large platform. This project provides a focused command-line workflow with clear reports, predictable defaults, and documentation that is easy to follow.

## Key Features

- Scans Python AST for risky constructs such as eval, exec, unsafe subprocess calls, and pickle loading.
- Adds custom rules for common unsafe patterns.
- Exports JSON and HTML reports.
- Local command-line workflow with Rich terminal output.
- Configuration validation with Pydantic.
- Tests and examples for the main user path.

## Use Cases

- Developer portfolio demonstrations.
- Data analysis and quality checks on local files.
- Security learning and defensive reviews.
- Repeatable command-line workflows for small teams.

## Requirements

- Python 3.10 or newer.
- A virtual environment is recommended.
- Dependencies listed in `requirements.txt`.

## Installation

```bash
git clone https://github.com/alfisyahry/securepy-auditor.git
cd securepy-auditor
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## Quick Start

```bash
securepy-auditor --help
securepy-auditor ./src --format json
```

## Command Examples

```bash
securepy-auditor ./src --format json
securepy-auditor --config config.toml --verbose --format json
```

## Configuration

Use `--config config.toml` or `--config config.json` to load runtime settings.

```toml
default_format = "json"
offline = true
max_file_mb = 50
redact_output = true
```

## Output Examples

```text
{'status': 'completed', 'output': 'report.html'}
```

## Safety Model

The auditor reports findings and examples only. It does not modify code by default and does not provide exploit payloads.

## Security Notes

- Do not run the tool on data you are not authorized to process.
- Review reports before sharing them outside your environment.
- Example configuration files contain dummy values only.
- Sensitive findings are redacted where applicable.

## Limitations

- This is an MVP designed for clear local workflows, not a full enterprise platform.
- Optional integrations are intentionally local-first.
- Large files may require additional tuning or optional dataframe dependencies.
- Planned features are listed in `docs/roadmap.md` instead of being described as completed.

## Roadmap

See `docs/roadmap.md` for planned improvements.

## FAQ

**Does this upload data anywhere?** No. The default workflow is local.

**Can I use it in CI?** Yes. Use JSON output and non-interactive flags.

**Does it overwrite source files?** No. Write workflows use a new output path unless explicit overwrite behavior is requested.

## Contributing

See `CONTRIBUTING.md`.

## License

MIT. See `LICENSE`.
