# 日本語クイックスタート

対象はmacOS、Python 3.11以上、Tkinterです。まず基板を接続せずに始めます。

1. ソースZIPを展開します。Macの「ターミナル」で `cd ` と入力し、`pyproject.toml`のある`MCUTriage`フォルダをドラッグしてReturnを押します。
2. そのフォルダで以下を実行します。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/python -m mcutriage
```

3. 「USB・シリアル」で一覧を確認し、データ通信対応ケーブルで基板を接続します。Bluetoothのポートは、基板未接続でも残ります。
4. IDEのエラーを貼り付けて「エラーを診断」を押します。観測結果・原因候補・不明を区別して読みます。
5. 「レポートを確認・編集」で個人情報を確認・削除してから保存します。自動送信はありません。

次回は同じフォルダで最後の1行だけ実行します。英語で起動するには末尾に `--lang en` を追加します。
画面が開かない場合は `python3 -m tkinter` でTkを確認します。ログの読み方は[エラー解説](ERROR_GUIDE.md)を参照してください。

Macでは⌘、Windows/LinuxではCtrlを使うショートカットを用意しています。

| 操作 | ショートカット |
| --- | --- |
| エラー入力へ移動 | ⌘L |
| 診断 | ⌘Return |
| 4つのタブへ移動 | ⌘1〜⌘4 |
| 再確認 | ⌘R |
| 日本語・英語の切り替え | ⌘ShiftL |
| レポートの編集画面を開く | ⌘ShiftE |
| レポート編集画面を閉じる | Escape |
| 次・前の操作へ移動 | Tab / ShiftTab |

起動に困ったら[Mac起動手順](MAC_START.ja.md)、実機確認は[StickS3手順](HARDWARE_STICKS3.ja.md)、対応範囲は[対応表](SUPPORT.md)を確認してください。
PyPIには公開していないので、導入は`pip install .`でローカルソースを指定します。
