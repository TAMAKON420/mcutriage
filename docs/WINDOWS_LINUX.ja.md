# Windows・Linux対応の設計メモ

現状は共通のログ分類とレポートを先に整備し、USBシリアルの列挙はpySerialに任せています。Windows・Linuxは実機未検証で、Arduino IDEとコアの検出は未対応です。

| 確認箇所 | Windows | Linux |
| --- | --- | --- |
| ポート一覧 | `COMn` とVID/PID。デバイスマネージャーの同じCOM番号と照合 | `/dev/ttyACM*` と `/dev/ttyUSB*`。USB属性が欠ける場合も一覧に残す |
| Arduinoコアの標準データディレクトリ | `%LOCALAPPDATA%\Arduino15`。Microsoft Store版で `ArduinoData` が使われる構成は別に確認 | `~/.arduino15`。ディストリビューションや配布形式ごとの差は未確認 |
| GUIの確認 | 100%・高DPI、小画面、Ctrlショートカット、ネイティブ保存 | Xvfbの自動テストに加え、GNOMEかKDEの実デスクトップと日本語表示 |
| 共有レポート | COM名、ユーザー名、UNCパスを初期出力に入れない | `/dev`の実パス、ユーザー名、マウント先を初期出力に入れない |

標準配置と例外を確認する資料。[Arduino15の公式案内](https://support.arduino.cc/hc/en-us/articles/360018448279-Open-the-Arduino15-folder) · [Arduino CLIの設定](https://arduino.github.io/arduino-cli/latest/configuration/) · [pySerialの列挙仕様](https://pyserial.readthedocs.io/en/latest/tools.html)

1. `environment.py`にOS別の標準データディレクトリ決定だけを足し、既存の `packages/<vendor>/hardware/<arch>/<version>/platform.txt` の探索を使い回す。標準ディレクトリ未発見と読み取り失敗を区別する。まずはカスタム配置を不明とし、CLI実行・レジストリ全体の探索・設定変更は不要。
2. OSごとのパス解決、ディレクトリ未作成、権限拒否、空白・日本語を含むパスを一時ディレクトリで試験する。OS名とパスを注入できる既存のテスト構成を使う。GUI側にパス判定を置かない。
3. CIの共通テストとLinux仮想GUIを確認後、各OSの実機で「未接続 → 接続 → 切断」と保存を試す。WindowsではCOM番号変化、Linuxでは一般ユーザーの権限不足・udevの差を確認する。自動診断でグループやドライバーを変更しない。[ArduinoのLinuxポートアクセス案内](https://support.arduino.cc/hc/en-us/articles/360016495679-Fix-port-access-on-Linux)
4. 実際に通ったOS・Python・Tk・ボードを組み合わせごとに記録し、対象をサポート表に追加する。ポート情報だけで通信可能、ドライバー正常、他アプリが使用していないと判定しない。
