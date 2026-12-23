# MCUTriage v0.1.0

## 日本語

Arduino・ESP32・M5Stackで「基板が見えない」「書き込みが止まった」ときに、次に確認することを探すmacOS向けの初回版です。

- USBシリアル一覧と接続履歴で、基板の抜き差しによる変化を確認できます。
- IDEの具体的なエラーを貼り付けると、ポート未選択、ESPの起動モード、M5Unified／M5GFXのヘッダー不足などを日英で説明します。原因が特定できないログは不明または候補として表示します。
- 共有用レポートの下書きから、生ログ、機器の固有情報、実際のパス、日時を省きます。自分で確認・編集してから保存できます。

Python 3.11以上とTkinterが必要です。ソースZIP内の `README.ja.md` に3コマンドの導入手順があり、`docs/ERROR_GUIDE.md` にはエラーを読む順番を掲載しています。配布ファイルはソースZIP・wheel・正規化したソースtarballです。

アプリが扱うのは一覧とログです。ポートを開く、ファームウェアを書き込む、設定を変更する、診断を外部に送信する操作はありません。StickS3の接続・切断3往復は保存した前回候補で確認しました。改訂版は通常のmacOSターミナルで85件のテストが成功しました。検証範囲は `docs/REVIEW_UPDATE.ja.md` を参照してください。Windows/Linuxや他機種の実機、占有時の強制排他、書き込みの成功は未検証です。

## English

MCUTriage is an initial macOS release for Arduino, ESP32 and M5Stack beginners who need a next step when a board is missing or an upload fails.

- Compare the serial port list and connection history before and after connecting a board.
- Paste a specific IDE error for an English or Japanese explanation. The app distinguishes an unselected port, an ESP boot-mode mismatch, missing M5 headers and other known cases, and indicates uncertainty.
- Review and edit a shareable text draft that omits raw logs, unique device details, actual paths and timestamps.

Use Python 3.11+ with Tk. The source ZIP includes a three-command setup in `README.md` and a walkthrough in `docs/ERROR_GUIDE.md`. Release assets include the source ZIP, a Python wheel and a normalized source tarball.

The app reads the port list and the log you provide without opening any port, flashing boards, changing settings or sending diagnostics. The preserved candidate recorded three StickS3 connection/disconnection cycles. The revised app passed 85 tests in a normal macOS Terminal. See `docs/REVIEW_UPDATE.ja.md` for checks and limits. Windows/Linux hardware, other board models, enforced exclusive locking and successful uploads have not been verified.

---

Download the assets with `SHA256SUMS` and verify them using `shasum -a 256 -c SHA256SUMS`.
[CI results](https://github.com/TAMAKON420/mcutriage/actions) · [Security reporting](https://github.com/TAMAKON420/mcutriage/security/policy)
