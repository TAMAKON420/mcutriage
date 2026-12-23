# Roadmap

This is a plan, not a list of verified capabilities or delivery dates.

## v0.1.0: first source release

- [x] Preserve the initial candidate's hardware checks, keyboard checks and screenshots.
- [x] Expand diagnosis coverage, simplify setup and minimize report data in the revised candidate.
- [x] Verify the revised GUI launch and tests in a normal macOS Terminal.
- [x] Verify the private GitHub Actions run and download the draft release assets for checksum comparison.
- [x] Document the [security reporting route](../SECURITY.md) and [release checks](FIRST_PUBLICATION.ja.md).

## Next quality iteration

- Add targeted synthetic logs from primary-source documentation and regressions
  for false positives; keep unknown outcomes explicit.
- Test other macOS/Python/Tk combinations, VoiceOver, small windows, the native save dialog and hubs.
- Extend manually verified Arduino/ESP32/M5Stack coverage without inferring exact
  board models from a shared USB chip.

## Later platform and distribution work

- Implement and test Windows/Linux environment collectors behind the current interface. [Design notes](WINDOWS_LINUX.ja.md)
- Evaluate signed/notarized macOS distribution and a bundled runtime.
- Consider stable report schemas and richer local help if beginner testing justifies them.

Automatic repair, port probing or firmware upload would change the product's
side effects and require separate design, consent and testing. They are not
committed features of this roadmap.
