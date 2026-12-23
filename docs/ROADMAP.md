# Roadmap

This is a plan, not a list of verified capabilities or delivery dates.

## v0.1.0: first source release

- [x] Preserve the initial candidate's hardware checks, keyboard checks and screenshots.
- [x] Expand diagnosis coverage, simplify setup and minimize report data in the revised candidate.
- [ ] Verify the revised GUI in a normal macOS Terminal, including smaller windows and saving.
- [ ] Validate CI in an explicitly authorized private repository before any public release.
- [ ] Finalize reporting routes and account identity, validate private release assets, then obtain separate publication approval.

## Next quality iteration

- Add targeted synthetic logs from primary-source documentation and regressions
  for false positives; keep unknown outcomes explicit.
- Test other macOS/Python/Tk combinations, VoiceOver, small screens and hubs.
- Extend manually verified Arduino/ESP32/M5Stack coverage without inferring exact
  board models from a shared USB chip.

## Later platform and distribution work

- Implement and test Windows/Linux environment collectors behind the current interface. [Design notes](WINDOWS_LINUX.ja.md)
- Evaluate signed/notarized macOS distribution and a bundled runtime.
- Consider stable report schemas and richer local help if beginner testing justifies them.

Automatic repair, port probing or firmware upload would change the product's
side effects and require separate design, consent and testing. They are not
committed features of this roadmap.
