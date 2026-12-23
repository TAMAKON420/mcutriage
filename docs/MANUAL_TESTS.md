# Manual validation checklist / 手動検証表

The table distinguishes completed local checks from remaining work. Record date,
OS, Python/Tk version, exact board model, procedure and result before changing status.
Do not infer successful fixes from a port being visible.

| Check | Expected behavior | Current status |
| --- | --- | --- |
| Launch on a normal macOS desktop | Japanese window and controls visible; no traceback | Observed on this Mac |
| Run without internet | Inventory, rules, language and report work locally | Automated logic guarded offline; full GUI not verified |
| Connect Arduino / ESP32 / M5Stack individually | New port and one connection event, details available where OS provides them | Three controlled StickS3 connections observed; other boards unverified |
| Disconnect / reconnect | Removal/addition events, no false board identity claim | Three controlled StickS3 disconnections observed; other conditions unverified |
| Bootloader changes port name | Old/new port appearances shown; model remains unknown | Hardware not verified |
| No board / Bluetooth-only ports | No cable/driver/hardware-failure verdict | Synthetic tests only |
| Other IDE has serial monitor open | MCUTriage never opens or resets the board | App code and blocked-open guards; advisory-lock hardware case verified, other apps unverified |
| Paste known / unknown errors | Candidate cause or Unknown, with concrete next checks | Automated logic tests only |
| Japanese / English | Controls and existing results switch; input persists | Local GUI test passed in normal Terminal |
| Edit report then save | Exact edited text saved; no raw log or unique port/serial field | Serializer and local GUI tests passed |
| Cancel / denied save | Cancel makes no file; failure shows a helpful message | Local GUI test passed |
| Close while scanning | Window closes; no late Tk calls or automatic device action | Local GUI test passed |
| Narrow window, Japanese fonts, keyboard-only operation | Readable text, scrollbars, logical tab order | Not verified |

The automated shell's native Tk initialization aborts before a Python exception;
normal Terminal works on this Mac. All 80 tests, including ten GUI tests, passed there.
Use `python3 -m tkinter` from a normal desktop terminal first. Do not change OS
security settings to work around this checklist. Required GUI CI uses Xvfb on Linux;
that is not a substitute for a macOS visual or physical-device check.

For one-operation-at-a-time hardware instructions, the occupied-port test boundary
and a result template, use [the StickS3 procedure](HARDWARE_STICKS3.ja.md).
See [validation records](VALIDATION.ja.md) for exact evidence and limits.
