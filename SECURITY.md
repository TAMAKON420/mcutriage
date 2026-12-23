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

This repository has not been uploaded yet. No private security-reporting channel
has been enabled or tested, and no contact email is invented in this policy.

During the initial private-repository phase, use a maintainer-approved private
channel or a repository discussion visible only to the intended collaborators.
Do not assume that an ordinary issue is confidential or that account settings
have already been configured.

Before general publication, the maintainer must enable and verify GitHub private
vulnerability reporting, or explicitly configure another private reporting route.
When enabled, use **Security → Report a vulnerability**, not a public issue, for
sensitive details. GitHub documents this as a feature of public repositories:
[reporting guidance](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately).

If no private route is available, ask for a reporting channel without including
exploit details, real logs, local paths, serial numbers or secrets. Supply only
the version, OS/Python/Tk versions, a sanitized summary and a synthetic reproducer.

## Release hygiene

Review source, screenshots, archive metadata and Git commit identity before any
upload. Normalize sdist ownership using the documented script. Do not include
virtual environments, raw diagnostic logs, private Git configuration or device IDs.
See [publication steps](docs/FIRST_PUBLICATION.ja.md) for the approval boundaries.
