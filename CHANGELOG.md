# Changelog

## 0.1.0 — initial release

### Review update

- Distinguish an unselected port, an ambiguous port-open error, ESP boot/chip
  mismatches, serial I/O failures, missing M5 libraries and sketch-size errors.
- Keep port refresh independent of development environment checks. Move log entry
  above the results and mark diagnoses stale when the user edits the input.
- Build report drafts without local paths, device labels, unique IDs or timestamps.
- Shorten source setup and document diagnostic examples, portability and launch plans.
- Keep the previous candidate's hardware results and this revision's checks separate
  in the [review record](docs/REVIEW_UPDATE.ja.md).

### Initial release

- Rename the working project from BoardDoctor to MCUTriage after checking public names.
- Add offline, read-only serial inventory, connection history, macOS Arduino traces,
  Japanese/English explanations, and editable redacted text reports.
- Add keyboard navigation, quick starts, real GUI screenshots, an original local
  logo, SECURITY policy, support matrix, roadmap and release preparation documents.

### Quality and verification

- Preserve independent compiler errors and distinguish header names from ports.
- Stop treating every `Error:` prefix as compilation evidence.
- Recognize the observed pySerial exclusive-lock error as a possible busy port.
- Preserve existing reports on failed saves and retain unknown states after failed
  enumeration.
- Preserve GUI selection/scroll positions; make Tab move focus out of text fields.
- Normalize sdist owner metadata and exclude private artifacts from release sources.
- The preserved candidate passed 80 tests in normal macOS Terminal, a fresh-environment launch,
  three controlled StickS3 connect/disconnect cycles, and an advisory-lock busy case.

The prepublication [GitHub Actions run](https://github.com/TAMAKON420/mcutriage/actions/runs/51243198539)
passed all 14 jobs. The revised app passed 85 tests in a normal macOS Terminal.
Other hardware/OS combinations, forced-exclusive behavior and fix effectiveness
remain unverified. Distributions are provided through GitHub Releases.
