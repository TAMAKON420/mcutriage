# Security policy

MCUTriage 0.1.x is an early-stage offline desktop tool. Only the current 0.1.x
source is intended to receive fixes; this is not a promise of a response deadline.

## Scope and data handling

- The application enumerates serial metadata and reads limited environment traces.
  It does not open ports, flash firmware, change DTR/RTS, install drivers, run IDE
  commands, change system settings, upload logs or contact a remote service.
- Pasted logs stay in the input widget until cleared or the app closes. The
  app keeps structured findings for its display. The report draft uses port
  aliases, product-level VID/PID, check statuses and findings. It omits raw logs,
  device-provided labels, unique identifiers, actual paths and timestamps.
- The editor saves reviewed text exactly as entered. Review additions before
  sharing and choose a local destination if the report should stay on the device.
- Treat arbitrary pasted logs and USB descriptions as untrusted data. Do not
  execute commands from a log or share credentials in an issue or screenshot.
- Test tools used by maintainers may have different permissions; a deliberate
  occupied-port hardware test is not part of the read-only application.

## Reporting

Use GitHub's [private vulnerability form](https://github.com/TAMAKON420/mcutriage/security/advisories/new)
or select **Security → Report a vulnerability**. Sign in to GitHub to submit a
report. Include the MCUTriage version, OS/Python/Tk versions, a sanitized summary
and steps to reproduce with synthetic data. Keep vulnerability details, raw logs,
local paths, serial numbers and credentials out of public issues.

脆弱性はGitHubの[非公開報告フォーム](https://github.com/TAMAKON420/mcutriage/security/advisories/new)からお知らせください。
アプリのバージョン、OS・Python・Tkのバージョン、個人情報を除いた概要、架空データでの再現手順を添えてください。

## Release hygiene

Review source, screenshots, archive metadata and Git commit identity before any
upload. Normalize sdist ownership using the documented script. Do not include
virtual environments, raw diagnostic logs, private Git configuration or device IDs.
See the [release checklist](docs/FIRST_PUBLICATION.ja.md) for the distribution checks.
