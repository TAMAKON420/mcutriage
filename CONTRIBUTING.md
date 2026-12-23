# Contributing

Japanese and English issues and pull requests are welcome. This is an early MVP.

1. Read the README, architecture notes and validation record.
2. Set up a venv and run `python -m pip install '.[dev]'`.
3. Make a small, focused change. Keep diagnostics independent of Tk.
4. Run `python -m pytest`, `python -m ruff check .`,
   `python -m ruff format --check .` and `python -m build`.
   Before distributing an sdist, run `python scripts/normalize_sdist.py dist/mcutriage-0.1.0.tar.gz`
   to remove local build-account ownership from its metadata.
5. Explain the observed problem, resulting behavior, evidence and any limits in your PR.

## Diagnostic changes

- Add anonymized, synthetic log examples and meaningful classification tests.
- Add Japanese and English explanations and concrete steps together.
- Link a primary source in `docs/RESEARCH.ja.md` when adding diagnostic advice.
- Preserve “unknown”; never infer an exact board, bad cable or missing driver
  from VID/PID or missing ports alone.
- Keep observations separate from hypotheses. Record actual hardware testing
  with OS, model, procedure and result; passing mocks are not hardware validation.
- Never introduce automatic serial opens, DTR/RTS changes, flashing, settings
  changes, privileged commands or process termination into this read-only MVP.

## Tests and OS adapters

Tests must not open real ports, use network services or inspect a contributor's
real home directory. Use injected providers and temporary directories. GUI tests
use a working Tk display; skipped GUI tests must be reported as skipped.
`MCUTRIAGE_REQUIRE_GUI=1` makes an unavailable display a failure.

Future Windows/Linux environment inspection belongs behind the collector
interface. Add tests using temporary filesystem layouts before enabling it.

## Privacy

Before posting logs or reports, remove usernames, paths, USB serials, email/IP/MAC
addresses, SSIDs, passwords and tokens. Automatic report redaction is only an aid.
Do not attach a raw real-world log as a fixture. If a report contains a secret,
remove the attachment and rotate that secret through its provider.

Contributions are provided under this repository's MIT license. Dependencies keep
their own licenses; do not copy incompatible code from comparison projects.
