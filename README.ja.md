<img src="assets/logo.png" width="88" alt="MCUTriageのロゴ">

# MCUTriage

[English](README.md) · MIT · Python 3.11以上 · macOS優先 · [v0.1.0](https://github.com/TAMAKON420/mcutriage/releases/tag/v0.1.0)

Arduino・ESP32・M5Stackを使い始めた人向けの、オフライン診断補助ツールです。
USBシリアル一覧、開発環境の痕跡、貼り付けたエラーを見比べ、理由と次の確認手順を日英で表示します。
**観測結果・原因候補・不明を区別**し、機器やシステム設定を自動変更しません。

![Mac上で実行中の日本語GUI](assets/screenshots/gui-ja.png)

開発中のmacOS実画面で、エラー文は架空の例です。v0.1.0では、エラー入力欄が結果の上にあります。

## 最初の起動

1. [v0.1.0の配布ページ](https://github.com/TAMAKON420/mcutriage/releases/tag/v0.1.0)から `mcutriage-0.1.0-source.zip` をダウンロードし、展開します。
2. Macの通常の「ターミナル」で `cd ` と入力し（末尾に半角空白）、このREADMEと`pyproject.toml`がある`MCUTriage`フォルダをFinderからドラッグしてReturnを押します。
3. 通常のターミナルで、Python 3.11以上を使って次を実行します。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/python -m mcutriage
```

`venv`はアプリ専用のPython環境です。`pip install .`は今いるフォルダから導入します。
**次回は同じフォルダで最後の1行だけ**実行します。英語で起動するには末尾に `--lang en` を追加します。
初回の依存パッケージ取得には通信が必要です。導入後はオフラインで使えます。
GUIが開かないときは `python3 -m tkinter` でTkのテスト画面が開くかを確認してください。

[短い起動手順](docs/QUICKSTART.ja.md) · [Mac起動のトラブル対処](docs/MAC_START.ja.md)

## 使い方

1. 「USB・シリアル」で一覧を確認してから、データ通信対応USBケーブルで基板を接続します。Bluetooth等のポートは基板未接続でも残ります。
2. 行を選択すると詳細を表示します。VID/PIDはUSB識別子で、型番を確定する情報ではありません。
3. 「開発環境」で標準配置・PATHの検出結果を確認します。未検出は未導入の断定ではありません。
4. IDEの具体的なエラーと直前の数行を貼り付け、「エラーを診断」を押します。入力を書き換えると再診断の案内が出ます。[エラーの読み方](docs/ERROR_GUIDE.md)も参照できます。
5. 「レポートを確認・編集」で残る個人情報を確認・削除してから保存します。保存しても外部送信しません。

約2秒ごとにポートを確認し、直近100件の履歴を保持します。開発環境は起動時と「再確認」を押したときに調べます。起動時に既にあるポートは接続イベントに数えません。
「ログを消去」で入力と取り消し履歴を消去します。
キーボードでは⌘Lで入力、⌘Returnで診断、⌘1〜4でタブ、⌘ShiftLで言語、⌘ShiftEでレポート、Escapeで編集画面を閉じます。Tab / ShiftTabで操作を移動できます。

## 対応範囲と安全性

- 最初の対応OSはmacOSです。前回候補の実画面の確認環境はApple Silicon / macOS 27.2.1 / Python 3.14.4 / Tcl/Tk 9.0です。
- 手動検証機はStickS3 / M5StickS3です。他のArduino・ESP32・M5Stackの実機対応を確認済みとは扱いません。
- [GitHub Actions](https://github.com/TAMAKON420/mcutriage/actions)でmacOS・Windows・Linuxの共通処理と、Linuxの仮想画面でGUIをテストしています。Windows・Linuxの実機は未検証で、IDE／コアの検出は未対応です。
- ポートを開く、データを送受信する、DTR/RTSを変える、リセット・書き込み・ドライバー導入・プロセス終了・OS/IDE設定変更は実行しません。
- ポートが見えても、通信成功・書き込み成功・未占有は証明されません。使用中の候補は、渡されたエラーログから説明します。
- 全USB機器を列挙するツールではありません。ポートがない結果だけで、ケーブル・ドライバー・起動モード・故障を区別できません。
- 環境確認は標準のArduinoアプリとArduino15内のコア、PATHに限定します。カスタム配置・ライブラリの完全性・実際のコンパイルは不明です。
- 下書きには生ログ、実際のパス・ポート名、機器名、固有番号、日時を含めません。追記を含め、共有前に全体を確認してください。
- 短い抜き差しは監視間隔の間に見逃すことがあります。一覧取得失敗は不明とし、架空の全切断イベントを作りません。

詳細は[対応表・既知の制限](docs/SUPPORT.md)、[前回候補の検証記録](docs/VALIDATION.ja.md)、[今回の検証記録](docs/REVIEW_UPDATE.ja.md)、[StickS3の手順](docs/HARDWARE_STICKS3.ja.md)を参照してください。

## 開発と配布

```sh
python -m pip install '.[dev]'
python -m pytest
MCUTRIAGE_REQUIRE_GUI=1 python -m pytest -m gui -q -ra
python -m ruff check src tests scripts
python -m ruff format --check src tests scripts
python -m build
python scripts/normalize_sdist.py dist/mcutriage-0.1.0.tar.gz
```

GUIテストは通常のターミナルで行います。Tkが使えない環境のスキップを成功に数えません。
pytestは`src`を優先します。通常インストール後にソースを編集したGUIを確認する場合は、再インストールするか`PYTHONPATH=src python -m mcutriage`を使います。
sdistはビルド端末の所有者情報を含むため、配布前に上記の正規化を必ず行います。
オフラインPCへは、接続できるPCで`python -m pip wheel . --wheel-dir wheelhouse`を実行してそのフォルダをコピーし、`python -m pip install --no-index --find-links=wheelhouse mcutriage`で導入できます。

[セキュリティ方針](SECURITY.md) · [貢献ガイド](CONTRIBUTING.md) · [変更履歴](CHANGELOG.md) · [ロードマップ](docs/ROADMAP.md) · [ライセンス](LICENSE)

[GitHub Releases](https://github.com/TAMAKON420/mcutriage/releases)からソースZIP、wheel、ソースtarball、チェックサムを取得できます。v0.1.0の配布先はGitHub Releasesです。
Arduino・Espressif・M5Stackとは独立したプロジェクトです。
